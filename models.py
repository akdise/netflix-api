from sqlalchemy import create_engine
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

from sqlalchemy import Column, Integer, String
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)


DATABASE_URL = "postgresql://postgres:postgres@db:5432/netflix"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


class Netflix(Base):
    __tablename__ = "netflix"

    id = Column(Integer, primary_key=True)

    show_id = Column(String)

    type = Column(String)

    title = Column(String)

    rating = Column(String)

    release_year = Column(Integer)

    category = Column(String)