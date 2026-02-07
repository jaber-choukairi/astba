"""
Seance (Session) model module
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.database import Base

class Seance(Base):
    """Training session model"""
    __tablename__ = "seances"
    
    id = Column(Integer, primary_key=True, index=True)
    formation_id = Column(Integer, ForeignKey("formations.id"))
    title = Column(String)
    date = Column(DateTime)
    duration_minutes = Column(Integer)
    location = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
