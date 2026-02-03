from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from pathlib import Path

# 1. путь к БД
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "database.db"

DATABASE_URL = f"sqlite:///{DB_PATH}"

# 2. engine — ОБЯЗАТЕЛЬНО выше sessionmaker
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# 3. session и Base
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


def init_db():
    from database import models
    Base.metadata.create_all(bind=engine)