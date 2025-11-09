import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

def fetch_page(url: str, use_selenium: bool = False) -> str:
    """
    Fetch HTML content using requests or Selenium if dynamic content is needed.
    """
    if use_selenium:
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")
        service = Service()  # default path, or provide chromedriver path if needed
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.get(url)
        time.sleep(3)  # wait for JS to load
        html = driver.page_source
        driver.quit()
        return html
    else:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text

def parse_titles(html: str) -> list:
    """
    Parse HTML and extract all <h1> and <h2> headings as example content.
    """
    soup = BeautifulSoup(html, "html.parser")
    titles = [h.get_text(strip=True) for h in soup.find_all(["h1", "h2"])]
    return titles
