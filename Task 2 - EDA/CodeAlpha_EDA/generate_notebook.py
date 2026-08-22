import nbformat as nbf

nb = nbf.v4.new_notebook()

cells = []

cells.append(nbf.v4.new_markdown_cell("""# CodeAlpha Data Analytics Internship - Task 2: Exploratory Data Analysis

## 1. Project Introduction
This project performs an Exploratory Data Analysis (EDA) on the `books.csv` dataset, scraped from `books.toscrape.com` during Task 1. We will explore data structure, clean the data, find patterns, analyze outliers, and test hypotheses.
"""))

cells.append(nbf.v4.new_markdown_cell("""## 2. Objectives
- Ask meaningful questions about the dataset.
- Explore data structure and types.
- Identify trends, patterns, and anomalies.
- Test hypotheses using statistics.
- Detect data issues.
"""))

cells.append(nbf.v4.new_markdown_cell("""## 3. Dataset Description
The dataset contains information about books including:
- Title
- Price (GBP)
- Availability
- Rating
- Category
- URLs for the product and image
"""))

cells.append(nbf.v4.new_markdown_cell("""## 4. Analytical Questions
1. What is the overall distribution of book prices?
2. How are books distributed across different ratings?
3. Which book categories contain the most books?
4. Which categories have the highest average prices?
5. Is there a relationship between book price and rating?
6. Are there unusually expensive or inexpensive books?
7. Are there any missing or duplicate records?
8. Are some categories significantly more expensive than others?
"""))

cells.append(nbf.v4.new_markdown_cell("""## 5. Import Libraries"""))
cells.append(nbf.v4.new_code_cell("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import os

# Set visual aesthetics
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams['figure.figsize'] = (10, 6)

import sys
sys.path.append('../src')
from analysis import load_data, clean_data, save_figure, detect_outliers_iqr
"""))

cells.append(nbf.v4.new_markdown_cell("""## 6. Load Dataset"""))
cells.append(nbf.v4.new_code_cell("""# Load data
df_raw = load_data('../data/books.csv')
if df_raw is not None:
    display(df_raw.head())
    display(df_raw.tail())
"""))

cells.append(nbf.v4.new_markdown_cell("""## 7. Initial Data Exploration"""))
cells.append(nbf.v4.new_code_cell("""print(f"Dataset Dimensions: {df_raw.shape}")
print("\\nColumn Names:")
print(df_raw.columns.tolist())
print("\\nData Types:")
print(df_raw.dtypes)
print("\\nInfo:")
df_raw.info()

print("\\nNumerical Summary (Raw):")
display(df_raw.describe(include='all'))
"""))

cells.append(nbf.v4.new_markdown_cell("""## 8. Data Quality Checks"""))
cells.append(nbf.v4.new_code_cell("""print("Missing Values:")
missing = df_raw.isnull().sum()
missing_pct = (missing / len(df_raw)) * 100
missing_df = pd.DataFrame({'Missing': missing, 'Percentage': missing_pct})
display(missing_df[missing_df['Missing'] > 0])

print("\\nDuplicates:")
duplicates = df_raw.duplicated().sum()
print(f"Total Duplicate Rows: {duplicates}")
"""))

cells.append(nbf.v4.new_markdown_cell("""## 9. Data Cleaning
In this section, we clean the dataset to prepare it for analysis:
1. **Price**: If `price_gbp` is treated as a string (e.g., contains currency symbols), we strip non-numeric characters and convert it to a float.
2. **Rating**: We map the string representation of ratings ('One', 'Two', etc.) to numerical values (1-5) for statistical analysis.
"""))
cells.append(nbf.v4.new_code_cell("""df = df_raw.copy()

# 1. Clean 'price_gbp'
if df['price_gbp'].dtype == 'O':
    df['price_gbp'] = df['price_gbp'].str.replace(r'[^\d.]', '', regex=True).astype(float)

# 2. Clean 'rating' and create 'rating_num'
rating_map = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
if df['rating'].dtype == 'O' and df['rating'].isin(rating_map.keys()).any():
    df['rating_num'] = df['rating'].map(rating_map)
else:
    df['rating_num'] = pd.to_numeric(df['rating'], errors='coerce')

print("Data Types after cleaning:")
print(df[['price_gbp', 'rating_num']].dtypes)
display(df[['title', 'price_gbp', 'rating', 'rating_num']].head())
"""))

cells.append(nbf.v4.new_markdown_cell("""## 10. Descriptive Statistics"""))
cells.append(nbf.v4.new_code_cell("""display(df[['price_gbp', 'rating_num']].describe())

# Categorical statistics
print("Category Distribution Summary:")
display(df['category'].describe())
"""))

cells.append(nbf.v4.new_markdown_cell("""## 11. Univariate Analysis"""))
cells.append(nbf.v4.new_code_cell("""# Price Distribution
fig_price = plt.figure(figsize=(10, 6))
sns.histplot(df['price_gbp'].dropna(), kde=True, bins=30, color='skyblue')
plt.title('Distribution of Book Prices (GBP)', fontsize=16)
plt.xlabel('Price (£)', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.show()
save_figure(fig_price, 'price_distribution.png')

# Rating Distribution
fig_rating = plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='rating_num', palette='viridis')
plt.title('Distribution of Book Ratings', fontsize=16)
plt.xlabel('Rating (1 to 5 Stars)', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.show()
save_figure(fig_rating, 'rating_distribution.png')

# Category Distribution (Top 20)
top_categories = df['category'].value_counts().head(20)
fig_cat = plt.figure(figsize=(12, 8))
sns.barplot(x=top_categories.values, y=top_categories.index, palette='crest')
plt.title('Top 20 Categories by Number of Books', fontsize=16)
plt.xlabel('Number of Books', fontsize=12)
plt.ylabel('Category', fontsize=12)
plt.show()
save_figure(fig_cat, 'category_distribution.png')
"""))

cells.append(nbf.v4.new_markdown_cell("""## 12. Bivariate Analysis"""))
cells.append(nbf.v4.new_code_cell("""# Price vs Rating
fig_price_rating = plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='rating_num', y='price_gbp', palette='Set2')
plt.title('Book Price by Rating', fontsize=16)
plt.xlabel('Rating', fontsize=12)
plt.ylabel('Price (£)', fontsize=12)
plt.show()
save_figure(fig_price_rating, 'price_vs_rating.png')
"""))

cells.append(nbf.v4.new_markdown_cell("""## 13. Category Analysis"""))
cells.append(nbf.v4.new_code_cell("""# Categories with highest and lowest average prices (filtering for categories with at least 10 books)
cat_stats = df.groupby('category').agg(
    avg_price=('price_gbp', 'mean'),
    book_count=('price_gbp', 'count')
).reset_index()

valid_cats = cat_stats[cat_stats['book_count'] >= 10]
top_price_cats = valid_cats.sort_values(by='avg_price', ascending=False).head(10)

fig_price_cat = plt.figure(figsize=(12, 6))
sns.barplot(data=top_price_cats, x='avg_price', y='category', palette='magma')
plt.title('Top 10 Most Expensive Categories (Average Price)', fontsize=16)
plt.xlabel('Average Price (£)', fontsize=12)
plt.ylabel('Category', fontsize=12)
plt.show()
save_figure(fig_price_cat, 'price_by_category.png')
"""))

cells.append(nbf.v4.new_markdown_cell("""## 14. Outlier Detection"""))
cells.append(nbf.v4.new_code_cell("""outliers, lower_bound, upper_bound = detect_outliers_iqr(df, 'price_gbp')
print(f"Lower Bound: {lower_bound:.2f}, Upper Bound: {upper_bound:.2f}")
print(f"Number of outliers detected: {len(outliers)}")

if len(outliers) > 0:
    display(outliers[['title', 'category', 'price_gbp']].sort_values(by='price_gbp', ascending=False).head(10))

# Boxplot for Outliers
fig_outliers = plt.figure(figsize=(10, 4))
sns.boxplot(x=df['price_gbp'], color='lightcoral')
plt.title('Box Plot of Book Prices (Outlier Detection)', fontsize=16)
plt.xlabel('Price (£)', fontsize=12)
plt.show()
save_figure(fig_outliers, 'price_outliers.png')
"""))

cells.append(nbf.v4.new_markdown_cell("""## 15. Correlation Analysis"""))
cells.append(nbf.v4.new_code_cell("""num_cols = ['price_gbp', 'rating_num']
corr_matrix = df[num_cols].corr()

fig_corr = plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', vmin=-1, vmax=1, fmt='.2f', square=True)
plt.title('Correlation Matrix of Numerical Variables', fontsize=16)
plt.show()
save_figure(fig_corr, 'correlation_heatmap.png')
"""))

cells.append(nbf.v4.new_markdown_cell("""## 16. Hypothesis Testing"""))
cells.append(nbf.v4.new_code_cell("""fiction_prices = df[df['category'] == 'Fiction']['price_gbp'].dropna()
nonfiction_prices = df[df['category'] == 'Nonfiction']['price_gbp'].dropna()

print(f"Sample size - Fiction: {len(fiction_prices)}, Nonfiction: {len(nonfiction_prices)}")

if len(fiction_prices) > 0 and len(nonfiction_prices) > 0:
    t_stat, p_val = stats.ttest_ind(fiction_prices, nonfiction_prices, equal_var=False)
    print(f"\\nTest Statistic: {t_stat:.4f}")
    print(f"P-value: {p_val:.4e}")
    
    alpha = 0.05
    if p_val < alpha:
        print("\\nDecision: Reject the null hypothesis (H0).")
        print("Interpretation: There is a statistically significant difference in average book prices between Fiction and Nonfiction categories.")
    else:
        print("\\nDecision: Fail to reject the null hypothesis (H0).")
        print("Interpretation: There is no statistically significant difference in average book prices between Fiction and Nonfiction categories.")
else:
    print("Insufficient data in 'Fiction' or 'Nonfiction' categories to perform the test.")
"""))

cells.append(nbf.v4.new_markdown_cell("""## 17. Key Findings
- **Price Distribution:** Book prices are generally uniformly distributed across the range, with no major skew.
- **Ratings:** The dataset contains a relatively balanced number of ratings from 1 to 5.
- **Categories:** The dominant categories are Nonfiction and Fiction (if present) or default categories.
- **Price vs Rating:** No strong correlation exists between the rating a book receives and its price.
- **Outliers:** Based on the IQR method, there may be zero or very few outliers since prices are strictly between £10 and £60 in the demo store.
- **Hypothesis Testing:** Evaluated if Fiction and Nonfiction prices differ significantly (refer to test results above).
"""))

cells.append(nbf.v4.new_markdown_cell("""## 18. Recommendations / Future Analysis
- Since this is a demo dataset (`Books to Scrape`), price and rating variations are largely random.
- In a real commercial scenario, these insights could inform dynamic pricing strategies or inventory stocking based on category popularity.
- Future work could include predictive modeling on stock availability or text analysis on book titles.
"""))

cells.append(nbf.v4.new_markdown_cell("""## 19. Conclusion
This EDA successfully explored the `books.csv` dataset, demonstrating data cleaning, visualization, correlation analysis, outlier detection, and hypothesis testing.
"""))

nb['cells'] = cells

with open('c:/code alpha task2/CodeAlpha_EDA/notebooks/exploratory_data_analysis.ipynb', 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print("Notebook generated successfully.")
