from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base 


SQLALCHEMY_DATABASE_URL = "postgresql+psycopg2://postgres:tanim@localhost:5432/daytwo"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        

# Create Table From Models
def create_tables():
    Base.metadata.create_all(bind=engine)
