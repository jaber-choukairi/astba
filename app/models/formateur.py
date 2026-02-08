"""
Model: Formateur
Représente un formateur ASTBA
"""
from sqlalchemy import Column, Integer, String, Date, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Formateur(Base):
    """
    Table: formateurs
    Les formateurs qui enseignent les formations
    """
    __tablename__ = "formateurs"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=True, index=True)
    telephone = Column(String(20), nullable=True)
    specialite = Column(String(150), nullable=True)
    date_embauche = Column(Date, nullable=False, default=datetime.now().date)
    actif = Column(Boolean, nullable=True, default=True)

    # Relationships
    formations = relationship("Formation", back_populates="formateur", cascade="all, delete-orphan")
    presences = relationship("Presence", back_populates="enregistre_par_formateur")

    def __repr__(self):
        return f"<Formateur id={self.id} {self.prenom} {self.nom}>"
