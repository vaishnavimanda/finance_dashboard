from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import SessionLocal
from models.record import FinancialRecord, RecordType

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/summary")
def summary(db: Session = Depends(get_db)):
    income = db.query(func.sum(FinancialRecord.amount)).filter(
        FinancialRecord.type == RecordType.INCOME,
        FinancialRecord.is_deleted == False
    ).scalar() or 0

    expense = db.query(func.sum(FinancialRecord.amount)).filter(
        FinancialRecord.type == RecordType.EXPENSE,
        FinancialRecord.is_deleted == False
    ).scalar() or 0

    return {
        "total_income": income,
        "total_expense": expense,
        "net_balance": income - expense
    }