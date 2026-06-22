# main.py
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import engine, Session, User, Transaction, Metric
from sqlalchemy.exc import IntegrityError
from datetime import datetime
from typing import List

app = FastAPI()

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Dependency to get a database session
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()

class TransactionRequest(BaseModel):
    recipient_name: str
    amount: float
    date: datetime

class MetricRequest(BaseModel):
    total_balance: float
    monthly_inflow: float
    monthly_outflow: float
    active_cards: int

# Login endpoint
@app.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    db = Session()
    user = db.query(User).filter(User.username == form_data.username).first()
    if not user or user.password != form_data.password:
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password"
        )
    return {"access_token": user.username, "token_type": "bearer"}

# Quick transfer endpoint
@app.post("/quick_transfer")
async def quick_transfer(transaction: TransactionRequest, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == token).first()
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid access token"
        )
    try:
        new_transaction = Transaction(recipient_name=transaction.recipient_name, amount=transaction.amount, date=transaction.date, user_id=user.id)
        db.add(new_transaction)
        db.commit()
        return {"message": "Transaction created successfully"}
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Failed to create transaction"
        )

# Transaction history endpoint
@app.get("/transactions")
async def get_transactions(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == token).first()
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid access token"
        )
    transactions = db.query(Transaction).filter(Transaction.user_id == user.id).all()
    return [{"id": t.id, "recipient_name": t.recipient_name, "amount": t.amount, "date": t.date} for t in transactions]

# Metrics endpoint
@app.post("/metrics")
async def create_metrics(metrics: MetricRequest, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == token).first()
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid access token"
        )
    try:
        new_metric = Metric(total_balance=metrics.total_balance, monthly_inflow=metrics.monthly_inflow, monthly_outflow=metrics.monthly_outflow, active_cards=metrics.active_cards, user_id=user.id)
        db.add(new_metric)
        db.commit()
        return {"message": "Metrics created successfully"}
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Failed to create metrics"
        )

# Get metrics endpoint
@app.get("/metrics")
async def get_metrics(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == token).first()
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid access token"
        )
    metrics = db.query(Metric).filter(Metric.user_id == user.id).all()
    return [{"id": m.id, "total_balance": m.total_balance, "monthly_inflow": m.monthly_inflow, "monthly_outflow": m.monthly_outflow, "active_cards": m.active_cards} for m in metrics]