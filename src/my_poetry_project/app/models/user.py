from my_poetry_project.enums import Severity
from sqlalchemy import Enum
from sqlalchemy import Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel
from .user_role import user_roles
from sqlalchemy import Column, String, Float, DateTime

class User(BaseModel):
    __tablename__ = "users"

    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    document_number = Column(String, unique=True, nullable=False)
    risk_score = Column(Float, nullable=False)
    trust_level = Column(Enum(Severity, name="Severity"), nullable=False)
    is_active = Column(Boolean, default=True)
    
    user_roles = relationship(
        "Role",
        secondary=user_roles,
        back_populates="users"
    )
    
    last_login = Column(DateTime, nullable=True)
