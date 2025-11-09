from app.robots_check import can_scrape
from app.scraper import fetch_page, parse_titles
from app.database import SessionLocal, ScrapedData, init_db

URL_TO_SCRAPE = "https://www.wikipedia.com"

def main():
    init_db()

    if not can_scrape(URL_TO_SCRAPE):
        print(f"Scraping is not allowed for {URL_TO_SCRAPE}")
        return
    
    html = fetch_page(URL_TO_SCRAPE)
    titles = parse_titles(html)

    #save to DB
    session = SessionLocal()
    for title in titles:
        record = ScrapedData(title=title)
        session.add(record)
    session.commit()
    session.close()

    print(f"Saved {len(titles)} items from {URL_TO_SCRAPE} into the database.")

if __name__ == "__main__":
    main()
    