from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Update this with your actual database settings
DATABASE_URL = "postgresql://postgres:Ye!7fJ!te_.!7aK@db.ayidjjqlujjjuaydqnhq.supabase.co:5432/postgres"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()