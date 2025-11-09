from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup

from app.robots_check import can_scrape
from app.database import SessionLocal, ScrapedData, init_db, clear_data

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")

# Initialize DB once
init_db()

def scrape_page_with_selenium(url: str):
    """Use Selenium headless to fetch page source."""
    options = Options()
    options.add_argument("--headless")  # Headless Chrome
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.get(url)
    html = driver.page_source
    driver.quit()
    return html

def parse_titles_bs(html: str):
    """Parse H2 titles using BeautifulSoup."""
    soup = BeautifulSoup(html, "html.parser")
    return [h2.get_text(strip=True) for h2 in soup.find_all("h2")]

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    session = SessionLocal()
    titles = session.query(ScrapedData).all()
    stats = {
        "total_titles": len(titles),
        "last_scrape": titles[-1].scraped_at if titles else None
    }
    session.close()
    return templates.TemplateResponse(
        "results.html",
        {"request": request, "titles": titles, "stats": stats, "error": None}
    )

@app.post("/scrape", response_class=HTMLResponse)
def scrape_url(request: Request, url: str = Form(...)):
    # Clear old data
    clear_data()

    # Check robots.txt
    if not can_scrape(url):
        return templates.TemplateResponse(
            "results.html",
            {"request": request, "titles": [], "stats": None, "error": f"Scraping not allowed for {url}"}
        )
    
    # Scrape with Selenium + parse
    try:
        html = scrape_page_with_selenium(url)
        titles_list = parse_titles_bs(html)
    except Exception as e:
        return templates.TemplateResponse(
            "results.html",
            {"request": request, "titles": [], "stats": None, "error": f"Scraping failed: {e}"}
        )

    # Save to DB
    session = SessionLocal()
    scraped_records = []
    for title in titles_list:
        record = ScrapedData(title=title)
        session.add(record)
        session.flush()  # ensure `id` is populated
        scraped_records.append({
            "id": record.id,
            "title": record.title,
            "scraped_at": record.scraped_at
        })
    session.commit()

    # Fetch stats
    total_titles = session.query(ScrapedData).count()
    last_scrape = session.query(ScrapedData).order_by(ScrapedData.scraped_at.desc()).first()
    stats = {
        "total_titles": total_titles,
        "last_scrape": last_scrape.scraped_at if last_scrape else None
    }

    session.close()

    return templates.TemplateResponse(
        "results.html",
        {"request": request, "titles": scraped_records, "stats": stats, "error": None}
    )
