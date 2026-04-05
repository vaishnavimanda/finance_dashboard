from pydantic import BaseModel
from datetime import date
from typing import Optional
from models.record import RecordType

class RecordCreate(BaseModel):
    amount: float
    type: RecordType
    category: str
    date: date
    notes: Optional[str]