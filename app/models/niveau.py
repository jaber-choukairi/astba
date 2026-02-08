"""
Model: Niveau
Chaque niveau a 6 séances obligatoires pour être validé.
"""
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Niveau(Base):
    """
    Table: niveaux
    Niveaux d'une formation (1 à 4 par formation)
    Chaque niveau DOIT avoir exactement 6 séances pour validation.
    """
    __tablename__ = "niveaux"

    id = Column(Integer, primary_key=True, index=True)
    formation_id = Column(Integer, ForeignKey("formations.id"), nullable=False, index=True)
    numero_niveau = Column(Integer, nullable=False)  # 1, 2, 3, 4
    nom = Column(String(100), nullable=False)

    # Relationships
    formation = relationship("Formation", back_populates="niveaux")
    seances = relationship("Seance", back_populates="niveau", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Niveau {self.numero_niveau} - {self.nom}>"
