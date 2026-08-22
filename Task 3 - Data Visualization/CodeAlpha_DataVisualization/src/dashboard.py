import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Book Data Analytics Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv('data/books.csv')
    df['price_gbp'] = pd.to_numeric(df['price_gbp'], errors='coerce')
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
    df.dropna(subset=['price_gbp', 'rating', 'category'], inplace=True)
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("Data file not found. Please ensure 'data/books.csv' exists.")
    st.stop()

st.title("Book Data Analytics Dashboard")

# KPIs
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Books", f"{len(df):,}")
col2.metric("Average Price", f"£{df['price_gbp'].mean():.2f}")
col3.metric("Average Rating", f"{df['rating'].mean():.1f} / 5")
col4.metric("Number of Categories", f"{df['category'].nunique()}")

# Filters
st.sidebar.header("Filters")
categories = st.sidebar.multiselect("Select Category", options=sorted(df['category'].unique()), default=[])
ratings = st.sidebar.slider("Select Rating Range", min_value=1, max_value=5, value=(1, 5))

filtered_df = df.copy()
if categories:
    filtered_df = filtered_df[filtered_df['category'].isin(categories)]
filtered_df = filtered_df[(filtered_df['rating'] >= ratings[0]) & (filtered_df['rating'] <= ratings[1])]

st.markdown("---")

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Price Distribution")
    fig1, ax1 = plt.subplots(figsize=(8, 4))
    sns.histplot(filtered_df['price_gbp'], kde=True, bins=20, color='royalblue', ax=ax1)
    ax1.set_xlabel('Price (£)')
    st.pyplot(fig1)

with col_right:
    st.subheader("Price vs Rating")
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    sns.scatterplot(data=filtered_df, x='price_gbp', y='rating', alpha=0.5, color='darkred', ax=ax2)
    ax2.set_xlabel('Price (£)')
    ax2.set_ylabel('Rating')
    ax2.set_yticks([1, 2, 3, 4, 5])
    st.pyplot(fig2)

col_left2, col_right2 = st.columns(2)

with col_left2:
    st.subheader("Books by Category (Top 10)")
    top_cats = filtered_df['category'].value_counts().head(10)
    st.bar_chart(top_cats)

with col_right2:
    st.subheader("Average Price by Category (Top 10 Highest)")
    if not filtered_df.empty:
        avg_price = filtered_df.groupby('category')['price_gbp'].mean().sort_values(ascending=False).head(10)
        st.bar_chart(avg_price)
    else:
        st.write("No data available for the selected filters.")
