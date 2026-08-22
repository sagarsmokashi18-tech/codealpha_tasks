# CodeAlpha — Data Visualization

## Overview

This project is the final submission for the **CodeAlpha Data Analytics Internship — Task 3**. The goal of this project is to transform a dataset of books into clear, meaningful, portfolio-quality visualizations and a coherent data story. It demonstrates the ability to extract actionable insights from data using Python, Pandas, Matplotlib, Seaborn, and Streamlit.

## Dataset

The dataset used in this project, `books.csv`, was collected during **CodeAlpha Task 1**. It was scraped from [books.toscrape.com](https://books.toscrape.com/) and contains information on 1,000 books across various categories.
Features included: `title`, `price_gbp`, `availability`, `rating`, `category`, `product_url`, `image_url`.

## Objectives

- **Data Visualization:** Create professional and clear visualizations to answer analytical questions.
- **Visual Storytelling:** Weave a coherent data story from the visualizations.
- **Pattern Discovery:** Understand the distribution of book prices and user ratings.
- **Category Comparison:** Identify top and bottom performing categories based on representation and average pricing.
- **Relationship Analysis:** Analyze if a relationship exists between book price and user ratings.
- **Anomaly Visualization:** Look for statistical outliers in pricing.

## Technologies Used

- **Python** (Data Analysis & Logic)
- **Pandas** & **NumPy** (Data manipulation and cleaning)
- **Matplotlib** & **Seaborn** (Static visualizations)
- **Jupyter Notebook** (Data storytelling and reproducible research)
- **Streamlit** (Interactive Dashboard)

## Visualizations

The following major charts were created and saved under `outputs/figures/`:
1. `01_price_distribution.png`: Histogram showing book prices are fairly evenly distributed between £10 and £60.
2. `02_rating_distribution.png`: Bar plot showing the balance of 1 to 5 star ratings.
3. `03_books_by_category.png`: Horizontal bar chart showing category prevalence (Default, Nonfiction, Sequential Art top the list).
4. `04_average_price_by_category.png`: Bar chart revealing that Suspense and Novels command the highest average prices.
5. `05_price_vs_rating.png`: Scatter plot confirming no meaningful association between price and rating.
6. `06_price_by_rating.png`: Box plot comparing price spreads across different ratings.
7. `07_category_price_comparison.png`: Focused chart contrasting the Top 5 highest and lowest priced categories.
8. `08_price_outliers.png`: Box plot showing that due to uniform pricing, there are no statistical price outliers.
9. `09_correlation_heatmap.png`: Heatmap demonstrating negligible correlation between numerical features.

## Dashboard

A simple, interactive dashboard was built using Streamlit. It displays key KPIs, allows filtering by Category and Rating, and visually presents the most important findings from the analysis dynamically.

## Project Structure

```text
CodeAlpha_DataVisualization/
│
├── data/
│   └── books.csv
├── notebooks/
│   └── data_visualization.ipynb
├── src/
│   ├── generate_notebook.py
│   └── dashboard.py
├── outputs/
│   ├── figures/
│   └── dashboard/
├── screenshots/
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation & Setup

1. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Run Notebook

To view the complete data story and generate static visualizations:
```bash
jupyter notebook notebooks/data_visualization.ipynb
```
*(Alternatively, execute the cells directly inside Jupyter Lab or VS Code).*

## Run Dashboard

To launch the interactive Streamlit dashboard locally:
```bash
streamlit run src/dashboard.py
```
*Note: If `streamlit` is not recognized, try running `python -m streamlit run src/dashboard.py`.*

## Key Findings

1. **Price Landscape:** The store does not specialize in budget or premium books; pricing is uniformly distributed up to approximately £60 without obvious statistical outliers.
2. **Category Representation:** The generic 'Default' category holds the most books. Among named genres, Nonfiction and Sequential Art have the largest representation.
3. **Category Pricing:** 'Suspense' books average the highest prices, while 'Crime' and 'Erotica' tend to be the lowest priced.
4. **Price vs. Rating Association:** The data clearly indicates virtually zero correlation between a book's cost and its customer rating. Higher prices do not guarantee better ratings.

## Future Improvements

- Incorporate an interactive dashboard with more complex dynamic filtering (e.g., using Plotly).
- Supplement the current dataset with historical sales data to track pricing trends over time.
- Implement predictive modeling to forecast pricing based on book features.
- Advanced text analysis on book titles for keyword popularity.
