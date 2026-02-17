from my_poetry_project.app.models.enums import Severity
from sqlalchemy import Enum
from sqlalchemy import Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel
from .user_role import user_roles
from sqlalchemy import Column, String, Float, DateTime

class User(BaseModel):
    __tablename__ = "users"

    email = Column(String(255), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    document_number = Column(String(50), unique=True, nullable=False)
    risk_score = Column(Float, nullable=False, default=0.0)
    trust_level = Column(Enum(Severity, name="Severity"), nullable=False, default=Severity.LOW)
    is_active = Column(Boolean, default=True)
    
    user_roles = relationship(
        "Role",
        secondary=user_roles,
        back_populates="users"
    )
    
    last_login = Column(DateTime, nullable=True)
