from sqlalchemy import create_engine, Column, String, Integer, DateTime, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://scraper_user:password123@localhost:5432/webscraper_db"

Base = declarative_base()
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)


class ScrapedData(Base):
    __tablename__ = "scraped_data"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    scraped_at = Column(DateTime(timezone=True), server_default=func.now())  # <-- Added timestamp

def init_db():
    Base.metadata.create_all(bind=engine)

def clear_data():
    session = SessionLocal()
    session.query(ScrapedData).delete()
    session.commit()
    session.close()
