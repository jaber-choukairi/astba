"""
Model: Formation
Une formation est composée de 4 niveaux, chaque niveau a 6 séances.
"""
from sqlalchemy import Column, Integer, String, Text, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Formation(Base):
    """
    Table: formations
    Structure de formations avec niveaux et séances
    Relation: 1 formateur → N formations
    """
    __tablename__ = "formations"

    id = Column(Integer, primary_key=True, index=True)
    formateur_id = Column(Integer, ForeignKey("formateurs.id"), nullable=False, index=True)
    nom = Column(String(150), nullable=False, index=True)
    description = Column(Text, nullable=True)
    date_creation = Column(Date, nullable=False, default=datetime.now().date)
    active = Column(Boolean, nullable=True, default=True)

    # Relationships
    formateur = relationship("Formateur", back_populates="formations")
    niveaux = relationship("Niveau", back_populates="formation", cascade="all, delete-orphan")
    inscriptions = relationship("Inscription", back_populates="formation", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Formation id={self.id} nom={self.nom}>"
