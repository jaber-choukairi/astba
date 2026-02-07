"""
Presence model module
"""
from sqlalchemy import Column, Integer, Boolean, DateTime, ForeignKey
from datetime import datetime
from app.database import Base

class Presence(Base):
    """Attendance record model"""
    __tablename__ = "presences"
    
    id = Column(Integer, primary_key=True, index=True)
    eleve_id = Column(Integer, ForeignKey("eleves.id"))
    seance_id = Column(Integer, ForeignKey("seances.id"))
    present = Column(Boolean, default=False)
    justified_absence = Column(Boolean, default=False)
    date_recorded = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
