"""
Eleve (Student) model module
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime
from app.database import Base

class Eleve(Base):
    """Student model"""
    __tablename__ = "eleves"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    matricule = Column(String, unique=True, index=True)
    date_inscription = Column(DateTime, default=datetime.utcnow)
    niveau_id = Column(Integer, ForeignKey("niveaux.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
