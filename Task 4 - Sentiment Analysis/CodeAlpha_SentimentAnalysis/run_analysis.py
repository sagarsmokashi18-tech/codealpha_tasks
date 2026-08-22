import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as plt_sns
from datasets import load_dataset
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import nltk
from nltk.corpus import stopwords
import re
from collections import Counter
from scipy.stats import chi2_contingency, f_oneway

def ensure_dirs():
    os.makedirs('data', exist_ok=True)
    os.makedirs('outputs/figures', exist_ok=True)
    os.makedirs('outputs/reports', exist_ok=True)
    os.makedirs('notebooks', exist_ok=True)
    os.makedirs('src', exist_ok=True)

def download_nltk_data():
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        nltk.download('stopwords')

def clean_and_tokenize(text, stop_words):
    text = str(text).lower()
    text = re.sub(r'[^\w\s]', '', text)
    words = text.split()
    words = [w for w in words if w not in stop_words and len(w) > 2]
    return words

def main():
    ensure_dirs()
    download_nltk_data()
    
    print("Loading dataset with streaming...")
    # Load from hugging face using streaming
    dataset = load_dataset("mteb/amazon_polarity", split="train", streaming=True)
    
    # Sample 20,000 records
    print("Sampling data...")
    sampled_dataset = list(dataset.take(20000))
    df = pd.DataFrame(sampled_dataset)
    
    # Map labels (0 = negative, 1 = positive)
    df['original_label'] = df['label'].map({1: 'Positive', 0: 'Negative'})
    
    # Use existing text column
    df['review_text'] = df['text'].fillna('')
    
    # Clean: remove empty reviews
    df['review_text'] = df['review_text'].str.strip()
    df = df[df['review_text'] != '']
    
    # Review length
    df['review_length'] = df['review_text'].apply(lambda x: len(str(x).split()))
    
    print("Running VADER...")
    analyzer = SentimentIntensityAnalyzer()
    
    pos_scores = []
    neg_scores = []
    neu_scores = []
    compound_scores = []
    sentiments = []
    
    for text in df['review_text']:
        scores = analyzer.polarity_scores(text)
        pos_scores.append(scores['pos'])
        neg_scores.append(scores['neg'])
        neu_scores.append(scores['neu'])
        compound_scores.append(scores['compound'])
        
        c = scores['compound']
        if c >= 0.05:
            sentiments.append('Positive')
        elif c <= -0.05:
            sentiments.append('Negative')
        else:
            sentiments.append('Neutral')
            
    df['positive_score'] = pos_scores
    df['negative_score'] = neg_scores
    df['neutral_score'] = neu_scores
    df['compound_score'] = compound_scores
    df['sentiment'] = sentiments
    
    print("Saving dataset...")
    df.to_csv('data/reviews.csv', index=False)
    
    print("Generating Visualizations...")
    plt_sns.set_theme(style="whitegrid")
    
    # 1. Sentiment Distribution
    plt.figure(figsize=(8, 6))
    sentiment_counts = df['sentiment'].value_counts(normalize=True) * 100
    ax = plt_sns.barplot(x=sentiment_counts.index, y=sentiment_counts.values, palette='viridis')
    plt.title('VADER Sentiment Distribution (%)')
    plt.ylabel('Percentage')
    for p in ax.patches:
        ax.annotate(f"{p.get_height():.1f}%", (p.get_x() + p.get_width() / 2., p.get_height()),
                    ha='center', va='center', xytext=(0, 5), textcoords='offset points')
    plt.savefig('outputs/figures/01_sentiment_distribution.png', bbox_inches='tight')
    plt.close()
    
    # 2. Review Length by Sentiment
    plt.figure(figsize=(10, 6))
    plt_sns.boxplot(x='sentiment', y='review_length', data=df, palette='viridis', showfliers=False)
    plt.title('Review Length by Sentiment (Excluding Outliers)')
    plt.ylabel('Review Length (Words)')
    plt.savefig('outputs/figures/02_review_length_by_sentiment.png', bbox_inches='tight')
    plt.close()
    
    # 3. Compound Score Distribution
    plt.figure(figsize=(10, 6))
    plt_sns.histplot(df['compound_score'], bins=50, kde=True, color='purple')
    plt.title('VADER Compound Score Distribution')
    plt.xlabel('Compound Score')
    plt.ylabel('Frequency')
    plt.savefig('outputs/figures/03_compound_score_distribution.png', bbox_inches='tight')
    plt.close()
    
    # 4 & 5. Word Frequencies
    print("Calculating word frequencies...")
    stop_words = set(stopwords.words('english'))
    # adding common amazon review noise words just in case
    stop_words.update(['book', 'one', 'would', 'get', 'like', 'good', 'great', 'read', 'really', 'even', 'much'])
    
    pos_reviews = " ".join(df[df['sentiment'] == 'Positive']['review_text'])
    neg_reviews = " ".join(df[df['sentiment'] == 'Negative']['review_text'])
    
    pos_words = clean_and_tokenize(pos_reviews, stop_words)
    neg_words = clean_and_tokenize(neg_reviews, stop_words)
    
    pos_freq = Counter(pos_words).most_common(20)
    neg_freq = Counter(neg_words).most_common(20)
    
    pos_df = pd.DataFrame(pos_freq, columns=['Word', 'Count'])
    neg_df = pd.DataFrame(neg_freq, columns=['Word', 'Count'])
    
    plt.figure(figsize=(10, 6))
    plt_sns.barplot(x='Count', y='Word', data=pos_df, palette='Greens_r')
    plt.title('Top 20 Words in Positive Reviews')
    plt.savefig('outputs/figures/04_positive_words.png', bbox_inches='tight')
    plt.close()
    
    plt.figure(figsize=(10, 6))
    plt_sns.barplot(x='Count', y='Word', data=neg_df, palette='Reds_r')
    plt.title('Top 20 Words in Negative Reviews')
    plt.savefig('outputs/figures/05_negative_words.png', bbox_inches='tight')
    plt.close()
    
    # 6. Original vs VADER Sentiment
    plt.figure(figsize=(8, 6))
    crosstab = pd.crosstab(df['original_label'], df['sentiment'], normalize='index') * 100
    crosstab.plot(kind='bar', stacked=True, figsize=(10, 6), colormap='viridis')
    plt.title('Original Label vs VADER Sentiment (%)')
    plt.ylabel('Percentage')
    plt.xticks(rotation=0)
    plt.legend(title='VADER Sentiment')
    plt.savefig('outputs/figures/06_original_vs_vader_sentiment.png', bbox_inches='tight')
    plt.close()

    print("Running Statistical Tests...")
    # Chi-Square Test
    contingency_table = pd.crosstab(df['original_label'], df['sentiment'])
    chi2, p_chi2, dof, expected = chi2_contingency(contingency_table)
    print(f"\nChi-Square Test (Original vs VADER):")
    print(f"Chi2: {chi2:.2f}, p-value: {p_chi2:.4e}")
    
    # ANOVA on Review Length
    pos_len = df[df['sentiment'] == 'Positive']['review_length']
    neg_len = df[df['sentiment'] == 'Negative']['review_length']
    neu_len = df[df['sentiment'] == 'Neutral']['review_length']
    f_stat, p_anova = f_oneway(pos_len, neg_len, neu_len)
    print(f"\nANOVA Test (Review Length by Sentiment):")
    print(f"F-statistic: {f_stat:.2f}, p-value: {p_anova:.4e}")

    # Key Findings to print
    print("\n--- Key Findings ---")
    print(f"Total Reviews: {len(df)}")
    print(df['sentiment'].value_counts())
    print(f"Average Review Length: {df['review_length'].mean():.2f}")
    
if __name__ == '__main__':
    main()
