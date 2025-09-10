# College Event Feedback Analysis

## Overview
This project analyzes student feedback from college events such as cultural fests, workshops, and seminars.  
The goal is to understand student satisfaction, highlight improvement areas, and visualize trends for better decision-making.

---

## Features
- **Data Cleaning:** Remove duplicates, handle missing values, normalize text.  
- **Exploratory Data Analysis (EDA):** Average ratings per event, rating distributions, feedback counts, and rating trends over time.  
- **Sentiment Analysis:** Classify feedback as Positive, Negative, or Neutral using VADER (Python) or keyword-based DAX in Power BI.  
- **Word Clouds:** Visualize most common words in positive and negative feedback.  
- **Power BI Dashboard:** Interactive visuals for KPIs, event comparison, sentiment analysis, trends, and word clouds.  

---

## Setup (Python / VS Code)
1. Create a virtual environment:
```bash
python -m venv analysis
analysis\Scripts\activate
````

2. Install required packages:

```bash
pip install pandas numpy matplotlib seaborn nltk textblob vaderSentiment wordcloud
```

3. Run the analysis script:

```bash
python analysis.py
```

---

## Power BI Dashboard

1. Import the exported CSVs:

   * `feedback_labeled.csv` → row-level data with sentiment
   * `aggregated_for_powerbi.csv` → summary for event-level KPIs
2. Create visuals:

   * Cards for Avg Rating, Total Feedbacks, % Positive, % Negative
   * Bar charts for Avg Rating per Event
   * Stacked bar charts for Sentiment by Event
   * Line chart for Rating trends over time
   * Word Clouds for Positive & Negative feedback
3. Add slicers:

   * Event Name
   * Department
   * Date

---

## Outputs

* `feedback_labeled.csv` → dataset with sentiment column
* `aggregated_for_powerbi.csv` → aggregated summary for dashboards
* Power BI dashboard with interactive KPIs, charts, and word clouds



![Dashboard](./ScreenShots/Screenshot%202025-09-10%20160743.png)
![Dashboard](./ScreenShots/Screenshot%202025-09-10%20160751.png)
![Dashboard](./ScreenShots/Screenshot%202025-09-10%20160824.png)
![Dashboard](./ScreenShots/Screenshot%202025-09-10%20160919.png)
![Dashboard](./ScreenShots/Screenshot%202025-09-10%20160902.png)
![Dashboard](./ScreenShots/Screenshot%202025-09-10%20162047.png)