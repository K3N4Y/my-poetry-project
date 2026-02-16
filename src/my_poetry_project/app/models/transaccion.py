from .base import BaseModel
from sqlalchemy import Column, String, Float, Integer, DateTime

class Transaccion(BaseModel):
    __tablename__ = "transactions"
    
    