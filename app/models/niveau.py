"""
Niveau (Level) model module
"""
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database import Base

class Niveau(Base):
    """Level model"""
    __tablename__ = "niveaux"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
