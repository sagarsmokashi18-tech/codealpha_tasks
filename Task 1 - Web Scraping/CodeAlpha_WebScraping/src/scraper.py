import requests
from bs4 import BeautifulSoup
import pandas as pd
import logging
from urllib.parse import urljoin
import os
import re
import concurrent.futures
import re

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s - %(message)s'
)

BASE_URL = 'https://books.toscrape.com/'

# Rating mapping
RATING_MAP = {
    'One': 1,
    'Two': 2,
    'Three': 3,
    'Four': 4,
    'Five': 5
}

def fetch_page(url):
    """Fetches the HTML content of a given URL."""
    try:
        response = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
        response.raise_for_status()
        return BeautifulSoup(response.content, 'html.parser')
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching {url}: {e}")
        return None

def extract_book_details(product_url):
    """Visits the individual product page to extract additional details."""
    soup = fetch_page(product_url)
    if not soup:
        return None
    
    details = {}
    
    # Extract category
    try:
        breadcrumb = soup.find('ul', class_='breadcrumb')
        if breadcrumb:
            links = breadcrumb.find_all('a')
            if len(links) > 2:
                details['category'] = links[2].text.strip()
            else:
                details['category'] = "Unknown"
        else:
            details['category'] = "Unknown"
    except Exception as e:
        logging.warning(f"Failed to extract category for {product_url}: {e}")
        details['category'] = "Unknown"
        
    return details

def parse_books(soup, current_url):
    """Parses the books listed on the current page."""
    books_data = []
    articles = soup.find_all('article', class_='product_pod')
    
    for article in articles:
        try:
            # 1. Title
            h3_link = article.find('h3').find('a')
            title = h3_link.get('title') or h3_link.text
            title = title.strip()
            
            # 5. Product URL
            relative_url = h3_link.get('href')
            product_url = urljoin(current_url, relative_url)
            
            # 6. Image URL
            image_relative_url = article.find('img').get('src')
            image_url = urljoin(current_url, image_relative_url)
            
            # 2. Price
            price_str = article.find('p', class_='price_color').text.strip()
            # The price usually starts with a currency symbol (e.g. £)
            price_gbp = re.sub(r'[^\d.]', '', price_str)
            price_gbp = float(price_gbp) if price_gbp else None
            
            # 3. Availability
            availability_str = article.find('p', class_='instock availability').text.strip()
            # Clean availability string (e.g., "In stock")
            availability = "In stock" if "in stock" in availability_str.lower() else "Out of stock"
            
            # 4. Rating
            rating_p = article.find('p', class_='star-rating')
            rating_classes = rating_p.get('class', []) if rating_p else []
            rating = None
            for cls in rating_classes:
                if cls in RATING_MAP:
                    rating = RATING_MAP[cls]
                    break
            
            book = {
                'title': title,
                'price_gbp': price_gbp,
                'availability': availability,
                'rating': rating,
                'category': None,
                'product_url': product_url,
                'image_url': image_url
            }
            books_data.append(book)
            
        except Exception as e:
            logging.warning(f"Error parsing a book: {e}")
            
    # Fetch details concurrently
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        future_to_book = {
            executor.submit(extract_book_details, book['product_url']): book 
            for book in books_data
        }
        for future in concurrent.futures.as_completed(future_to_book):
            book = future_to_book[future]
            try:
                details = future.result()
                category = details.get('category', 'Unknown') if details else 'Unknown'
                book['category'] = category
            except Exception as e:
                logging.warning(f"Error fetching details for {book['product_url']}: {e}")
                book['category'] = 'Unknown'
            
    return books_data

def get_next_page(soup, current_url):
    """Finds the URL for the next page, if it exists."""
    next_btn = soup.find('li', class_='next')
    if next_btn:
        next_link = next_btn.find('a').get('href')
        return urljoin(current_url, next_link)
    return None

def clean_data(df):
    """Performs data cleaning before saving."""
    # Remove duplicates
    initial_len = len(df)
    df.drop_duplicates(subset=['product_url'], inplace=True)
    if len(df) < initial_len:
        logging.info(f"Removed {initial_len - len(df)} duplicate rows.")
        
    # Handle missing values (basic handling)
    df.fillna({'rating': 0, 'price_gbp': 0.0}, inplace=True)
    
    # Strip whitespace for text columns
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].astype(str).str.strip()
        
    return df

def save_data(data, filepath):
    """Saves the data to a CSV file."""
    # Ensure directory exists
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    df = pd.DataFrame(data)
    df = clean_data(df)
    
    # Recommended final columns
    columns_order = [
        'title', 'price_gbp', 'availability', 'rating', 
        'category', 'product_url', 'image_url'
    ]
    df = df[columns_order]
    
    df.to_csv(filepath, index=False, encoding='utf-8')
    logging.info(f"Dataset saved to {filepath}")

def scrape_books():
    """Main function to orchestrate the scraping process."""
    logging.info("Starting scraper...")
    current_url = BASE_URL
    all_books = []
    page_count = 0
    
    while current_url:
        page_count += 1
        logging.info(f"Scraping page {page_count}: {current_url}")
        soup = fetch_page(current_url)
        
        if not soup:
            break
            
        books_on_page = parse_books(soup, current_url)
        all_books.extend(books_on_page)
        
        logging.info(f"Page {page_count} scraped — {len(books_on_page)} books")
        
        current_url = get_next_page(soup, current_url)
        
    logging.info("Scraping completed.")
    logging.info(f"Pages scraped: {page_count}")
    logging.info(f"Books collected: {len(all_books)}")
    
    return all_books

if __name__ == '__main__':
    data_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
    csv_path = os.path.join(data_dir, 'books.csv')
    
    books_data = scrape_books()
    if books_data:
        save_data(books_data, csv_path)
    else:
        logging.error("No data collected.")
