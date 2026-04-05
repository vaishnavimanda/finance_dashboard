from sqlalchemy.orm import Session
from models.record import FinancialRecord

def create_record(db: Session, data, user_id):
    record = FinancialRecord(**data.dict(), user_id=user_id)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

def get_records(db: Session):
    return db.query(FinancialRecord).filter_by(is_deleted=False).all()