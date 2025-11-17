from sqlalchemy import create_engine
from sqlalchmy.orm import sessionmaker, declarative_base
from myapp.src.myapp.core import settings

engine = create_engine(
    settings.DATABASE_URL,
    future=True,
)

SessionLocal = sessionmaker(autocommit= False, autoflush= False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
