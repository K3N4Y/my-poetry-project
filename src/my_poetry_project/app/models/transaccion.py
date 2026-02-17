from sqlalchemy import Enum
from .base import BaseModel
from sqlalchemy import Column, String, Float, Integer, DateTime, JSON, ForeignKey
from my_poetry_project.app.models.enums import TransactionType, TransactionStatus

class Transaccion(BaseModel):
    __tablename__ = "transactions"
    
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    amount = Column(Float, nullable=False)
    currency = Column(String(3), nullable=False)
    source_account = Column(String(255), nullable=False)
    destination_account = Column(String(255), nullable=False)
    transaction_date = Column(DateTime, nullable=False, index=True)
    transaction_type = Column(Enum(TransactionType), nullable=False)
    status = Column(Enum(TransactionStatus), nullable=False, index=True)
    ip_address = Column(String(50), nullable=False)
    device_info = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)
    risk_score = Column(Float, nullable=False)
    metadata = Column(JSON, nullable=False)