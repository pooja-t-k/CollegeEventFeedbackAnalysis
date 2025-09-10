import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv("feedback_dataset.csv", parse_dates=['date'])

print("Rows:", len(df))
print(df.head())


print("Dataset shape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())
print("\nUnique events:", df['event_name'].nunique())
print("Events:", df['event_name'].unique())

avg_rating = df.groupby('event_name')['rating'].mean().sort_values(ascending=False)
print("\nAverage rating per event:\n", avg_rating)

plt.figure(figsize=(8,5))
sns.barplot(x=avg_rating.values, y=avg_rating.index, palette="viridis")
plt.title("Average Rating per Event")
plt.xlabel("Average Rating")
plt.ylabel("Event")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x='rating', data=df, palette="Set2")
plt.title("Rating Distribution")
plt.show()

feedback_count = df['event_name'].value_counts()
print("\nFeedback count per event:\n", feedback_count)

plt.figure(figsize=(8,5))
sns.barplot(x=feedback_count.values, y=feedback_count.index, palette="coolwarm")
plt.title("Number of Feedbacks per Event")
plt.xlabel("Count")
plt.ylabel("Event")
plt.show()

df['date'] = pd.to_datetime(df['date'])
rating_trend = df.groupby(df['date'].dt.to_period("M"))['rating'].mean()

plt.figure(figsize=(8,5))
rating_trend.plot(marker='o')
plt.title("Average Rating Over Time")
plt.xlabel("Month")
plt.ylabel("Average Rating")
plt.show()
