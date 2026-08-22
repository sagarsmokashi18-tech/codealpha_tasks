import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image
import os

st.set_page_config(page_title="Amazon Review Sentiment Dashboard", layout="wide")

st.title("Amazon Review Sentiment Dashboard")

@st.cache_data
def load_data():
    if os.path.exists('data/reviews.csv'):
        return pd.read_csv('data/reviews.csv')
    return pd.DataFrame()

df = load_data()

if df.empty:
    st.warning("Data not found. Please run the analysis notebook/script first to generate data/reviews.csv")
else:
    # Sidebar filters
    st.sidebar.header("Filters")
    sentiment_filter = st.sidebar.multiselect(
        "Select Sentiment",
        options=df['sentiment'].unique(),
        default=df['sentiment'].unique()
    )
    
    orig_label_filter = st.sidebar.multiselect(
        "Select Original Label",
        options=df['original_label'].unique(),
        default=df['original_label'].unique()
    )
    
    filtered_df = df[(df['sentiment'].isin(sentiment_filter)) & (df['original_label'].isin(orig_label_filter))]

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    total_reviews = len(filtered_df)
    pos_perc = (len(filtered_df[filtered_df['sentiment'] == 'Positive']) / total_reviews * 100) if total_reviews > 0 else 0
    neu_perc = (len(filtered_df[filtered_df['sentiment'] == 'Neutral']) / total_reviews * 100) if total_reviews > 0 else 0
    neg_perc = (len(filtered_df[filtered_df['sentiment'] == 'Negative']) / total_reviews * 100) if total_reviews > 0 else 0

    col1.metric("Total Reviews", f"{total_reviews:,}")
    col2.metric("Positive %", f"{pos_perc:.1f}%")
    col3.metric("Neutral %", f"{neu_perc:.1f}%")
    col4.metric("Negative %", f"{neg_perc:.1f}%")

    st.markdown("---")

    # Load pre-generated figures if available, or generate dynamic ones
    st.subheader("Key Visualizations")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Sentiment Distribution", "Compound Score", "Review Length", "Word Frequencies"])
    
    with tab1:
        st.markdown("### VADER Sentiment vs Original Label")
        if os.path.exists('outputs/figures/06_original_vs_vader_sentiment.png'):
            st.image('outputs/figures/06_original_vs_vader_sentiment.png')
        else:
            st.info("Chart not found. Run analysis first.")
            
    with tab2:
        st.markdown("### VADER Compound Score Distribution")
        if os.path.exists('outputs/figures/03_compound_score_distribution.png'):
            st.image('outputs/figures/03_compound_score_distribution.png')
        else:
            st.info("Chart not found.")
            
    with tab3:
        st.markdown("### Review Length by Sentiment")
        if os.path.exists('outputs/figures/02_review_length_by_sentiment.png'):
            st.image('outputs/figures/02_review_length_by_sentiment.png')
        else:
            st.info("Chart not found.")
            
    with tab4:
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("#### Positive Words")
            if os.path.exists('outputs/figures/04_positive_words.png'):
                st.image('outputs/figures/04_positive_words.png', use_container_width=True)
        with col_b:
            st.markdown("#### Negative Words")
            if os.path.exists('outputs/figures/05_negative_words.png'):
                st.image('outputs/figures/05_negative_words.png', use_container_width=True)
                
    st.markdown("---")
    st.subheader("Sample Reviews")
    st.dataframe(filtered_df[['sentiment', 'original_label', 'compound_score', 'review_length', 'review_text']].head(100))
