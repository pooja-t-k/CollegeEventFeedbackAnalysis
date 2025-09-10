import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from wordcloud import WordCloud
import nltk

# --- Download NLTK resources (first run only) ---
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# =======================
# Step 1: Load Dataset
# =======================
df = pd.read_csv("feedback_dataset.csv", parse_dates=['date'])
print("Dataset shape:", df.shape)
print(df.head())

# =======================
# Step 2: Clean Data
# =======================
# Drop duplicates
df = df.drop_duplicates()

# Ensure rating numeric
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

# Drop rows missing essential info
df = df.dropna(subset=['event_id','date'])

# Fill missing feedback with empty text
df['feedback_text'] = df['feedback_text'].fillna("").astype(str).str.strip()

# Normalize feedback text
df['feedback_text'] = df['feedback_text'].str.replace(r'\s+',' ', regex=True).str.lower()

print("\nAfter cleaning:", df.shape)

# Step 3: Exploratory Analysis (EDA)
print("\nUnique Events:", df['event_name'].unique())

# Avg rating per event
avg_rating = df.groupby('event_name')['rating'].mean().sort_values(ascending=False)
print("\nAverage Rating per Event:\n", avg_rating)

plt.figure(figsize=(8,5))
sns.barplot(x=avg_rating.values, y=avg_rating.index, palette="viridis")
plt.title("Average Rating per Event")
plt.xlabel("Average Rating")
plt.show()

# Rating distribution
plt.figure(figsize=(6,4))
sns.countplot(x='rating', data=df, palette="Set2")
plt.title("Overall Rating Distribution")
plt.show()

# Feedback count per event
feedback_count = df['event_name'].value_counts()
plt.figure(figsize=(8,5))
sns.barplot(x=feedback_count.values, y=feedback_count.index, palette="coolwarm")
plt.title("Feedback Count per Event")
plt.xlabel("Count")
plt.ylabel("Event")
plt.show()

# Trend over time
df['date'] = pd.to_datetime(df['date'])
rating_trend = df.groupby(df['date'].dt.to_period("M"))['rating'].mean()
rating_trend.plot(marker='o', figsize=(8,5))
plt.title("Average Rating Over Time")
plt.xlabel("Month")
plt.ylabel("Average Rating")
plt.show()

# Step 4: Sentiment Analysis
analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    score = analyzer.polarity_scores(text)['compound']
    if score >= 0.05:
        return 'positive'
    elif score <= -0.05:
        return 'negative'
    else:
        return 'neutral'

df['sentiment'] = df['feedback_text'].apply(get_sentiment)

print("\nSentiment distribution:\n", df['sentiment'].value_counts())

# Plot sentiment distribution
plt.figure(figsize=(6,4))
sns.countplot(x='sentiment', data=df, order=['positive','neutral','negative'], palette="Set1")
plt.title("Overall Sentiment Distribution")
plt.show()

# Sentiment by Event
sentiment_event = df.groupby(['event_name','sentiment']).size().unstack(fill_value=0)
sentiment_event.plot(kind='bar', stacked=True, figsize=(10,6), colormap='coolwarm')
plt.title("Sentiment by Event")
plt.xlabel("Event")
plt.ylabel("Count of Feedbacks")
plt.xticks(rotation=45, ha='right')
plt.show()

# Step 5: Word Clouds
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def clean_text_for_wc(txt):
    tokens = nltk.word_tokenize(txt)
    tokens = [lemmatizer.lemmatize(t) for t in tokens if t.isalpha() and t not in stop_words and len(t) > 2]
    return " ".join(tokens)

neg_text = " ".join(df[df['sentiment']=='negative']['feedback_text'].map(clean_text_for_wc))
pos_text = " ".join(df[df['sentiment']=='positive']['feedback_text'].map(clean_text_for_wc))

wc_neg = WordCloud(width=800, height=400, background_color="white").generate(neg_text)
wc_pos = WordCloud(width=800, height=400, background_color="white").generate(pos_text)

plt.figure(figsize=(10,5))
plt.imshow(wc_pos, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud - Positive Feedback")
plt.show()

plt.figure(figsize=(10,5))
plt.imshow(wc_neg, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud - Negative Feedback")
plt.show()

# Step 6: Export for Power BI
agg = df.groupby(['event_id','event_name']).agg(
    avg_rating=('rating','mean'),
    num_feedbacks=('feedback_text','count'),
    pos_count=('sentiment', lambda x: (x=='positive').sum()),
    neg_count=('sentiment', lambda x: (x=='negative').sum()),
).reset_index()

agg['pos_pct'] = agg['pos_count'] / agg['num_feedbacks']
agg['neg_pct'] = agg['neg_count'] / agg['num_feedbacks']

df.to_csv("feedback_labeled.csv", index=False)
agg.to_csv("aggregated_for_powerbi.csv", index=False)

print("\nFiles saved: feedback_labeled.csv, aggregated_for_powerbi.csv")
