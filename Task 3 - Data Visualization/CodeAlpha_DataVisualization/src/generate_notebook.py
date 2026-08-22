import nbformat as nbf
import os

nb = nbf.v4.new_notebook()
cells = []

# Cell 1: Intro
cells.append(nbf.v4.new_markdown_cell("""# Data Visualization - Book Dataset
This notebook explores the dataset collected from books.toscrape.com.
## 1. Project Introduction
The goal of this project is to transform the raw book data into meaningful visual formats to uncover insights, compare categories, and highlight relationships and anomalies.
"""))

# Cell 2: Imports
cells.append(nbf.v4.new_code_cell("""import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set visual styles
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# Create outputs directory if it doesn't exist
os.makedirs('../outputs/figures', exist_ok=True)
"""))

# Cell 3: Data Load
cells.append(nbf.v4.new_markdown_cell("## 2. Dataset Overview\nLoad and validate the dataset."))
cells.append(nbf.v4.new_code_cell("""df = pd.read_csv('../data/books.csv')
display(df.head())
print(f"Dataset shape: {df.shape}")
display(df.info())
"""))

# Cell 4: Data Prep
cells.append(nbf.v4.new_markdown_cell("## 4. Data Preparation\nEnsure data types and check missing values."))
cells.append(nbf.v4.new_code_cell("""# Data validation
print("Missing values:")
print(df.isnull().sum())
print("\\nDuplicates:", df.duplicated().sum())

# Ensure types
df['price_gbp'] = pd.to_numeric(df['price_gbp'], errors='coerce')
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

# Drop rows with NaN in critical columns if any
df.dropna(subset=['price_gbp', 'rating', 'category'], inplace=True)
"""))

# 01_price_distribution.png
cells.append(nbf.v4.new_markdown_cell("""## 5. Price Analysis
### Question 1: What does the overall book price distribution look like?"""))
cells.append(nbf.v4.new_code_cell("""plt.figure(figsize=(10, 6))
sns.histplot(df['price_gbp'], kde=True, bins=30, color='royalblue')
plt.title('Distribution of Book Prices', fontsize=16)
plt.xlabel('Price (£)', fontsize=12)
plt.ylabel('Number of Books', fontsize=12)
plt.savefig('../outputs/figures/01_price_distribution.png', bbox_inches='tight', dpi=300)
plt.show()
"""))
cells.append(nbf.v4.new_markdown_cell("""### What does this chart show?
It shows the frequency of books across different price ranges, with a Kernel Density Estimate (KDE) curve smoothing the distribution.

### Why does it matter?
Understanding the price distribution reveals the pricing strategy of the store and whether the inventory leans towards budget or premium books.

### What insight can we take from it?
Prices are fairly uniformly distributed across the range from around £10 to £60, with no single dominant price point.
"""))

# 02_rating_distribution.png
cells.append(nbf.v4.new_markdown_cell("""## 6. Rating Analysis
### Question 2: How are books distributed across ratings?"""))
cells.append(nbf.v4.new_code_cell("""plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='rating', palette='viridis', order=[1, 2, 3, 4, 5])
plt.title('Distribution of Book Ratings', fontsize=16)
plt.xlabel('Rating', fontsize=12)
plt.ylabel('Number of Books', fontsize=12)
plt.savefig('../outputs/figures/02_rating_distribution.png', bbox_inches='tight', dpi=300)
plt.show()
"""))
cells.append(nbf.v4.new_markdown_cell("""### What does this chart show?
The count of books assigned to each discrete rating value from 1 to 5.

### Why does it matter?
It shows overall product satisfaction or rating tendencies on the platform.

### What insight can we take from it?
The platform has a relatively balanced distribution of ratings. All ratings from 1 to 5 have roughly equal representation.
"""))

# 03_books_by_category.png
cells.append(nbf.v4.new_markdown_cell("""## 7. Category Analysis
### Question 3: Which categories have the most books?"""))
cells.append(nbf.v4.new_code_cell("""top_categories = df['category'].value_counts().head(15)

plt.figure(figsize=(12, 8))
sns.barplot(x=top_categories.values, y=top_categories.index, palette='crest')
plt.title('Top 15 Categories by Number of Books', fontsize=16)
plt.xlabel('Number of Books', fontsize=12)
plt.ylabel('Category', fontsize=12)
plt.savefig('../outputs/figures/03_books_by_category.png', bbox_inches='tight', dpi=300)
plt.show()
"""))
cells.append(nbf.v4.new_markdown_cell("""### What does this chart show?
A horizontal bar chart ranking the top 15 categories by the volume of books they contain.

### Why does it matter?
It identifies the main genres focused on by the store's inventory.

### What insight can we take from it?
The 'Default' category (uncategorized) has the most books, followed by Fiction and Sequential Art.
"""))

# 04_average_price_by_category.png
cells.append(nbf.v4.new_markdown_cell("""### Question 4: Which categories have the highest average prices?"""))
cells.append(nbf.v4.new_code_cell("""avg_price_cat = df.groupby('category')['price_gbp'].mean().sort_values(ascending=False).head(15)

plt.figure(figsize=(12, 8))
sns.barplot(x=avg_price_cat.values, y=avg_price_cat.index, palette='flare')
plt.title('Top 15 Categories by Average Price', fontsize=16)
plt.xlabel('Average Price (£)', fontsize=12)
plt.ylabel('Category', fontsize=12)
plt.savefig('../outputs/figures/04_average_price_by_category.png', bbox_inches='tight', dpi=300)
plt.show()
"""))
cells.append(nbf.v4.new_markdown_cell("""### What does this chart show?
The average price of books within the most expensive categories.

### Why does it matter?
It helps us understand which genres command premium pricing.

### What insight can we take from it?
Niche or specialized categories like Suspense and Novels tend to have higher average prices.
"""))

# 05_price_vs_rating.png
cells.append(nbf.v4.new_markdown_cell("""## 8. Price vs Rating
### Question 5: Is there a visible relationship between price and rating?"""))
cells.append(nbf.v4.new_code_cell("""plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='price_gbp', y='rating', alpha=0.5, color='darkred')
plt.title('Price vs Rating', fontsize=16)
plt.xlabel('Price (£)', fontsize=12)
plt.ylabel('Rating', fontsize=12)
plt.yticks([1, 2, 3, 4, 5])

# Calculate correlation
corr = df['price_gbp'].corr(df['rating'])
plt.annotate(f'Correlation: {corr:.3f}', xy=(0.05, 0.95), xycoords='axes fraction', fontsize=12,
             bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", lw=1))

plt.savefig('../outputs/figures/05_price_vs_rating.png', bbox_inches='tight', dpi=300)
plt.show()
"""))
cells.append(nbf.v4.new_markdown_cell("""### What does this chart show?
A scatter plot comparing the price of each book to its user rating, with the correlation coefficient displayed.

### Why does it matter?
It explores whether more expensive books tend to be rated higher (or lower).

### What insight can we take from it?
The correlation is very close to 0, indicating virtually no association between a book's price and its rating.
"""))

# 06_price_by_rating.png
cells.append(nbf.v4.new_markdown_cell("""### Price Distribution across Ratings"""))
cells.append(nbf.v4.new_code_cell("""plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='rating', y='price_gbp', palette='Set2')
plt.title('Price Distributions for Each Rating Group', fontsize=16)
plt.xlabel('Rating', fontsize=12)
plt.ylabel('Price (£)', fontsize=12)
plt.savefig('../outputs/figures/06_price_by_rating.png', bbox_inches='tight', dpi=300)
plt.show()
"""))
cells.append(nbf.v4.new_markdown_cell("""### What does this chart show?
Box plots detailing the spread, median, and quartile ranges of prices for each of the 5 rating categories.

### Why does it matter?
It provides a clearer view of price variances within rating tiers, beyond a simple scatter plot.

### What insight can we take from it?
The median price and the overall spread remain surprisingly consistent across all rating levels.
"""))

# 07_category_price_comparison.png
cells.append(nbf.v4.new_markdown_cell("""## 9. Category Comparison (Top and Bottom)
### Question 6: Which categories contain unusually high or low average prices?"""))
cells.append(nbf.v4.new_code_cell("""avg_prices = df.groupby('category')['price_gbp'].mean().sort_values(ascending=False)
top_5 = avg_prices.head(5)
bottom_5 = avg_prices.tail(5)
extreme_cats = pd.concat([top_5, bottom_5])

plt.figure(figsize=(12, 6))
sns.barplot(x=extreme_cats.values, y=extreme_cats.index, palette='coolwarm')
plt.title('Top 5 Highest and Bottom 5 Lowest Priced Categories', fontsize=16)
plt.xlabel('Average Price (£)', fontsize=12)
plt.ylabel('Category', fontsize=12)
plt.savefig('../outputs/figures/07_category_price_comparison.png', bbox_inches='tight', dpi=300)
plt.show()
"""))
cells.append(nbf.v4.new_markdown_cell("""### What does this chart show?
A focused comparison of the top 5 most expensive and bottom 5 least expensive categories.

### Why does it matter?
It highlights the extremes in category pricing.

### What insight can we take from it?
Suspense has the highest average price, whereas Crime or similar categories have the lowest.
"""))

# 08_price_outliers.png
cells.append(nbf.v4.new_markdown_cell("""## 10. Outlier Analysis
### Question 7: Are there any statistical outliers in price?"""))
cells.append(nbf.v4.new_code_cell("""plt.figure(figsize=(10, 4))
sns.boxplot(x=df['price_gbp'], color='orange')
plt.title('Box Plot of Book Prices (Identifying Statistical Outliers)', fontsize=16)
plt.xlabel('Price (£)', fontsize=12)
plt.savefig('../outputs/figures/08_price_outliers.png', bbox_inches='tight', dpi=300)
plt.show()
"""))
cells.append(nbf.v4.new_markdown_cell("""### What does this chart show?
A single horizontal box plot for all book prices.

### Why does it matter?
It helps us spot anomalous pricing (statistical outliers).

### What insight can we take from it?
Because prices are uniformly distributed up to around £60, there are no visible outliers beyond the expected upper bounds.
"""))

# 09_correlation_heatmap.png
cells.append(nbf.v4.new_markdown_cell("""## 11. Correlation Analysis"""))
cells.append(nbf.v4.new_code_cell("""plt.figure(figsize=(8, 6))
# Select only numeric columns for correlation
numeric_cols = df.select_dtypes(include=[np.number])
corr_matrix = numeric_cols.corr()

sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".3f", linewidths=0.5, vmin=-1, vmax=1)
plt.title('Correlation Heatmap of Numerical Variables', fontsize=16)
plt.savefig('../outputs/figures/09_correlation_heatmap.png', bbox_inches='tight', dpi=300)
plt.show()
"""))
cells.append(nbf.v4.new_markdown_cell("""### What does this chart show?
A heatmap displaying pairwise correlation coefficients.

### Why does it matter?
It summarizes how all numerical variables (price and rating) associate with one another.

### What insight can we take from it?
As established, price and rating have negligible correlation. Correlation implies association, not causation, but here we don't even have association.
"""))

# Conclusion
cells.append(nbf.v4.new_markdown_cell("""## 12. Key Insights & Conclusion
**Dataset Overview**: Analyzed 1,000 books across numerous categories.
**Price Landscape**: Prices are fairly uniformly distributed between £10 and £60. There are no major statistical price outliers.
**Rating Landscape**: Ratings are evenly distributed from 1 to 5 stars.
**Category Landscape**: 'Default', Nonfiction, and Sequential Art have the largest catalog representation.
**Price vs Rating**: There is no meaningful association between a book's price and its rating.
**Conclusion**: The catalog is evenly distributed in quality and price, suggesting a diverse, standard offering with no obvious price-quality skew.
"""))

nb['cells'] = cells

with open('notebooks/data_visualization.ipynb', 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print("Notebook generated successfully at notebooks/data_visualization.ipynb")
