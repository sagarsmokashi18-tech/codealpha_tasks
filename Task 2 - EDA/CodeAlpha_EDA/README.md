# CodeAlpha — Exploratory Data Analysis

## Overview
This project performs an Exploratory Data Analysis (EDA) on a book dataset collected during CodeAlpha Task 1 (Web Scraping). The goal of this analysis is to uncover underlying structures, anomalies, and statistical relationships within the dataset using Python and data science libraries.

## Objectives
- **Data Exploration**: Investigate dataset structure, distributions, and summary statistics.
- **Data Cleaning**: Standardize data types, handle potential missing values, and prepare data for analysis.
- **Statistical Analysis**: Extract descriptive statistics across various categories.
- **Visualization**: Use Matplotlib and Seaborn to clearly depict trends.
- **Anomaly Detection**: Use methods like IQR (Interquartile Range) to find price outliers.
- **Hypothesis Testing**: Use independent t-tests to determine statistical significance between book prices in different categories.

## Dataset
The dataset `books.csv` was sourced from [Books to Scrape](https://books.toscrape.com/), a demo website for web scraping.
Main fields include:
- `title`: The title of the book.
- `price_gbp`: The book's price in GBP.
- `availability`: Stock status.
- `rating`: The star rating (1 to 5).
- `category`: The genre of the book.
- `product_url`: The URL to the book's product page.
- `image_url`: The URL to the book's cover image.

## Analytical Questions
The EDA addresses the following questions:
1. What is the overall distribution of book prices?
2. How are books distributed across different ratings?
3. Which book categories contain the most books?
4. Which categories have the highest average prices?
5. Is there a relationship between book price and rating?
6. Are there unusually expensive or inexpensive books?
7. Are there any missing or duplicate records?
8. Are some categories significantly more expensive than others?

## Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Jupyter Notebook

## Project Structure
```text
CodeAlpha_EDA/
│
├── data/
│   └── books.csv
│
├── notebooks/
│   └── exploratory_data_analysis.ipynb
│
├── src/
│   ├── __init__.py
│   └── analysis.py
│
├── outputs/
│   ├── figures/
│   └── reports/
│
├── screenshots/
│
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run

1. Clone or navigate to the repository.
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Launch Jupyter Notebook:
   ```bash
   jupyter notebook
   ```
5. Open `notebooks/exploratory_data_analysis.ipynb` and run the cells.

## Key Findings
- **Data Quality**: The dataset contains 1000 records with 0 missing values and 0 duplicate rows.
- **Price Distribution**: Book prices range from approximately £10 to £60, uniformly distributed across the demo dataset without major skew.
- **Outliers**: Using the IQR method, 0 price outliers were detected.
- **Categories**: 'Default', 'Nonfiction', and 'Sequential Art' are among the categories containing the most books.
- **Correlation**: The correlation matrix showed no meaningful correlation between a book's price and its rating.
- **Hypothesis Testing**: An independent t-test comparing average prices between 'Fiction' and 'Nonfiction' categories yielded a p-value of `0.4320`. Since `p > 0.05`, we fail to reject the null hypothesis, concluding there is no statistically significant difference in average price between these categories.

## Conclusion
This EDA thoroughly examined the books dataset. Because the source is a practice scraping site, prices and ratings are largely randomized, meaning strong correlations or significant category differences are absent. However, the analysis pipeline successfully demonstrates robust data cleaning, exploratory visualization, and statistical validation techniques applicable to real-world commercial datasets.

## Future Improvements
- **Interactive Dashboards**: Build a Plotly or Streamlit dashboard to explore categories dynamically.
- **Predictive Modeling**: Incorporate regression models if real-world historical sales data is introduced.
- **Natural Language Processing (NLP)**: Perform sentiment analysis or keyword clustering on book titles.
