"""
Certificat (Certificate) model module
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float
from datetime import datetime
from app.database import Base

class Certificat(Base):
    """Certificate model"""
    __tablename__ = "certificats"
    
    id = Column(Integer, primary_key=True, index=True)
    eleve_id = Column(Integer, ForeignKey("eleves.id"))
    formation_id = Column(Integer, ForeignKey("formations.id"))
    certificate_number = Column(String, unique=True, index=True)
    issue_date = Column(DateTime, default=datetime.utcnow)
    grade = Column(Float)
    status = Column(String)  # pending, issued, revoked
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
