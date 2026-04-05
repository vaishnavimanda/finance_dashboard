from sqlalchemy import Column, String, Float, Date, Enum, Boolean, ForeignKey
import enum, uuid
from database import Base

class RecordType(str, enum.Enum):
    INCOME = "INCOME"
    EXPENSE = "EXPENSE"

class FinancialRecord(Base):
    __tablename__ = "records"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    amount = Column(Float)
    type = Column(Enum(RecordType))
    category = Column(String(50))
    date = Column(Date)
    notes = Column(String(255))
    is_deleted = Column(Boolean, default=False)
    user_id = Column(String(36), ForeignKey("users.id"))