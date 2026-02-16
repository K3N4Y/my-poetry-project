from sqlalchemy import Column, String, Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel

class Role(BaseModel):
    __tablename__ = "roles"
    
    name = Column(String(50), unique=True, nullable=False)
    description = Column(String(200), nullable=True)
    is_active = Column(Boolean, default=True)
    
    # Relación many-to-many con User
    users = relationship(
        "User",
        secondary="user_roles",
        back_populates="user_roles"
    )
    
    def __repr__(self):
        return f"<Role(name='{self.name}')>"
