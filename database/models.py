from sqlalchemy import create_engine, Column, String, Integer, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

Base = declarative_base()

class Headline(Base):
    __tablename__ = "headlines"
    id = Column(Integer, primary_key=True)
    site = Column(String)
    headline = Column(String)
    link = Column(String, unique=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    summary = Column(String, nullable=True)
    topic = Column(String, nullable=True)

def setup_db(uri):
    engine = create_engine(uri)
    Base.metadata.create_all(engine)
    return sessionmaker(bind=engine)