# Amazon Product Review Sentiment Analysis

## Overview
This project analyzes Amazon product reviews using Natural Language Processing (NLP) and VADER (Valence Aware Dictionary and sEntiment Reasoner) sentiment analysis. It classifies reviews into Positive, Neutral, and Negative sentiments to uncover patterns in customer feedback and satisfaction.

## Objectives
* **Sentiment Classification**: Apply lexicon-based sentiment analysis (VADER) on product reviews.
* **Text Analysis**: Clean and process text while preserving critical punctuation and sentiment-bearing structures.
* **Sentiment Visualization**: Generate professional, clear visualizations showing sentiment distribution and correlations.
* **Word-Frequency Analysis**: Identify the most common meaningful words in both positive and negative reviews.
* **Statistical Analysis**: Perform statistical tests to evaluate the relationship between review length, original labels, and VADER sentiment.
* **Business Insights**: Derive actionable intelligence for product improvement and customer satisfaction monitoring.

## Dataset
* **Name**: Amazon Polarity (Hugging Face Datasets)
* **Source**: `amazon_polarity` dataset from the `datasets` library.
* **Sample Size**: 20,000 records (reproducibly sampled using a fixed random seed of 42).
* **Original Labels**: Binary (1 = Positive, 0 = Negative).
* **Sampling Method**: `dataset.shuffle(seed=42).select(range(20000))` on the `train` split.

## Methodology
```text
Amazon Reviews
      ↓
Data Cleaning
      ↓
Text Analysis
      ↓
VADER
      ↓
Positive / Neutral / Negative
      ↓
Visualization
      ↓
Insights
```

## Technologies
* Python
* Pandas
* NumPy
* Hugging Face Datasets (`datasets`)
* VADER (`vaderSentiment`)
* NLTK
* Matplotlib
* Seaborn
* SciPy
* Jupyter Notebook
* Streamlit (for dashboard)

## Project Structure
```text
CodeAlpha_SentimentAnalysis/
│
├── data/
│   └── reviews.csv
│
├── notebooks/
│   └── sentiment_analysis.ipynb
│
├── src/
│   ├── dashboard.py
│
├── outputs/
│   └── figures/
│       ├── 01_sentiment_distribution.png
│       ├── 02_review_length_by_sentiment.png
│       ├── 03_compound_score_distribution.png
│       ├── 04_positive_words.png
│       ├── 05_negative_words.png
│       └── 06_original_vs_vader_sentiment.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation
Create a virtual environment and install dependencies:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run Notebook
```bash
jupyter notebook
```
Open `notebooks/sentiment_analysis.ipynb` to view the full analysis.

## Run Dashboard
To run the interactive Streamlit dashboard:
```bash
streamlit run src/dashboard.py
```

## Key Findings
* **Sentiment Distribution**: Out of 20,000 processed reviews, VADER classified 14,057 (70.3%) as Positive, 5,464 (27.3%) as Negative, and 479 (2.4%) as Neutral.
* **Review Length**: The average review length is 79.19 words.
* **Statistical Significance**: 
    * **Review Length vs Sentiment (ANOVA)**: There is a statistically significant difference in review lengths between sentiment groups (F = 98.27, p = 3.40e-43).
    * **Original vs VADER (Chi-Square)**: VADER sentiment classification shows a highly significant dependence on the original dataset labels (Chi2 = 4758.23, p = 0.00).
* **Word Analysis**: The most frequent words in positive reviews generally denote satisfaction (e.g., *love*, *best*, *time*), whereas negative reviews frequently use words of dissatisfaction (e.g., *money*, *first*, *bad*).

## Limitations
* **Lexicon Limitations**: VADER is lexicon-based and may struggle with complex sarcasm or context-dependent phrases.
* **Binary vs Three-Class Mismatch**: The original dataset (Amazon Polarity) is strictly binary, whereas VADER introduces a third 'Neutral' class, leading to expected mismatches in comparison.
* **Sample Size**: Due to processing constraints, the analysis is performed on a 20,000-record sample rather than the full dataset (which has millions of records).
* **Context**: Sentiment does not necessarily explain the exact reason for customer satisfaction or dissatisfaction without deeper Aspect-Based Sentiment Analysis (ABSA).

## Future Improvements
* Implementation of transformer-based models (e.g., RoBERTa or BERT) for context-aware sentiment analysis.
* Aspect-Based Sentiment Analysis to directly link sentiment to specific product features.
* Real-time review monitoring and dynamic API integration.
* Multilingual sentiment analysis to handle global product reviews.
