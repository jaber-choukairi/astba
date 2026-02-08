"""
Model: Eleve
Représente un élève dans le système ASTBA
"""
from sqlalchemy import Column, Integer, String, Date, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Eleve(Base):
    """
    Table: eleves
    Les élèves inscrits au système de formations
    """
    __tablename__ = "eleves"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    date_naissance = Column(Date, nullable=True)
    email = Column(String(150), unique=True, nullable=True, index=True)
    telephone = Column(String(20), nullable=True)
    adresse = Column(Text, nullable=True)
    date_inscription = Column(Date, nullable=False, default=datetime.now().date)
    actif = Column(Boolean, nullable=True, default=True)

    # Relationships
    inscriptions = relationship("Inscription", back_populates="eleve", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Eleve id={self.id} {self.prenom} {self.nom}>"
