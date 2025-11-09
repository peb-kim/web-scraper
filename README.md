# Web Scraper Project 🕸️

## Overview
This project is a simple Python web scraper that:
1. Checks a site’s `robots.txt` for permissions  
2. Uses BeautifulSoup and Selenium to extract page data  
3. Saves results into a PostgreSQL database  
4. Runs all processes cleanly from `main.py`

## Stack
- Python
- BeautifulSoup4
- Selenium
- PostgreSQL
- SQLAlchemy

## Usage
1. Activate your virtual environment  
2. Run `python app/main.py` to start scraping  
3. All scraped data is stored in the connected PostgreSQL database
