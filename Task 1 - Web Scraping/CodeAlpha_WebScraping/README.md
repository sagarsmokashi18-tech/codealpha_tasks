# Book Data Web Scraper

## Overview
This project is part of the **CodeAlpha Data Analytics Internship — Task 1**. It demonstrates web scraping using Python by collecting structured book information from [Books to Scrape](https://books.toscrape.com/), a website specifically designed for scraping practice. The scraper navigates through pagination, extracts detailed book data, and exports it to a cleaned CSV dataset for further analysis.

## Objectives
* **Web Scraping:** Navigate and extract data from web pages automatically.
* **HTML Parsing:** Extract specific elements (titles, prices, URLs) from the DOM.
* **Pagination Handling:** Detect and follow "Next" links to traverse all available pages.
* **Data Cleaning:** Normalize price and rating formats, convert relative URLs to absolute URLs, and handle missing values.
* **Dataset Creation:** Output a structured CSV dataset ready for Exploratory Data Analysis (EDA).

## Technologies
* Python
* Requests
* BeautifulSoup4
* Pandas
* Jupyter Notebook
* Git/GitHub

## Dataset Fields
The generated dataset (`data/books.csv`) contains the following fields:
* `title`: The title of the book.
* `price_gbp`: The price of the book in GBP (numeric).
* `availability`: The stock status (e.g., "In stock").
* `rating`: The star rating of the book (numeric 1-5).
* `category`: The genre or category of the book.
* `product_url`: The absolute URL to the book's detail page.
* `image_url`: The absolute URL to the book's cover image.

## Project Structure
```text
CodeAlpha_WebScraping/
├── data/
│   └── books.csv
├── src/
│   ├── __init__.py
│   └── scraper.py
├── notebooks/
│   └── scraping_analysis.ipynb
├── screenshots/
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Installation

Clone the repository and set up a virtual environment:

```bash
git clone <repository-url>
cd CodeAlpha_WebScraping
python -m venv venv
```

Activate the virtual environment (Windows):
```bash
venv\Scripts\activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## Run

To execute the web scraper:

```bash
python src/scraper.py
```

The resulting dataset will be saved automatically to `data/books.csv`. 
To view the basic data analysis, open the Jupyter Notebook:
```bash
jupyter notebook notebooks/scraping_analysis.ipynb
```

## Results
* **Number of pages scraped:** 50
* **Number of books collected:** 1000
* **Dataset location:** `data/books.csv`

## Future Improvements
* **Scheduling automatic scraping:** Implement cron jobs or Windows Task Scheduler to update the dataset periodically.
* **Database storage:** Save the extracted data into a SQLite or PostgreSQL database instead of a CSV file.
* **Dashboard creation:** Use Streamlit or Dash to create an interactive web dashboard for visualizing the dataset.
* **Advanced analytics:** Perform deeper statistical analysis or NLP on book titles.
* **More metadata extraction:** Extract book descriptions, UPC codes, and review counts.
