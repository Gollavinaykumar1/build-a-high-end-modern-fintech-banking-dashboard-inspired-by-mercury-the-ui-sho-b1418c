# database.py
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

# Create a database engine
engine = create_engine(os.getenv('DATABASE_URL'))

# Create a session maker
Session = sessionmaker(bind=engine)

# Create a base class for models
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String)
    password = Column(String)

class Transaction(Base):
    __tablename__ = 'transactions'
    id = Column(Integer, primary_key=True)
    recipient_name = Column(String)
    amount = Column(Float)
    date = Column(DateTime)
    user_id = Column(Integer)

class Metric(Base):
    __tablename__ = 'metrics'
    id = Column(Integer, primary_key=True)
    total_balance = Column(Float)
    monthly_inflow = Column(Float)
    monthly_outflow = Column(Float)
    active_cards = Column(Integer)
    user_id = Column(Integer)

# Create all tables
Base.metadata.create_all(engine)