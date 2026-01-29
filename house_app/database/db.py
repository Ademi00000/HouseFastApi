from house_app.database import models
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import create_engine
from sqlalchemy.orm import declarative_base


DB_URL = 'postgresql://postgres:admin@localhost/house_fast'
engine = create_engine(DB_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()
