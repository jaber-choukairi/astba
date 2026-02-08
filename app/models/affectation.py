# app/models/affectation.py
"""
Affectation model module - Correspond à la table MySQL 'affectations'
"""
from sqlalchemy import Column, Integer, ForeignKey, Date, Enum
from datetime import date
from app.database import Base
from sqlalchemy.orm import relationship


class Affectation(Base):
    __tablename__ = "affectations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    formateur_id = Column(Integer, ForeignKey("formateurs.id"))
    formation_id = Column(Integer, ForeignKey("formations.id"))
    date_affectation = Column(Date, default=date.today)
    statut = Column(Enum('active', 'terminee'), default='active')