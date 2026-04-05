from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from schemas.record import RecordCreate
from services import record_service

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_record(data: RecordCreate, db: Session = Depends(get_db)):
    user_id = "demo-user"  # replace later with auth
    return record_service.create_record(db, data, user_id)

@router.get("/")
def get_records(db: Session = Depends(get_db)):
    return record_service.get_records(db)