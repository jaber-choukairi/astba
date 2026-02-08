"""
Model: Seance
Une séance est une session de formation au sein d'un niveau.
"""
from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Seance(Base):
    """
    Table: seances
    Sessions de formation (6 par niveau obligatoirement)
    """
    __tablename__ = "seances"

    id = Column(Integer, primary_key=True, index=True)
    niveau_id = Column(Integer, ForeignKey("niveaux.id"), nullable=False, index=True)
    numero_seance = Column(Integer, nullable=False)  # 1-6 par niveau
    titre = Column(String(150), nullable=True)
    description = Column(Text, nullable=True)
    date_prevue = Column(Date, nullable=True)
    duree_minutes = Column(Integer, nullable=True, default=120)

    # Relationships
    niveau = relationship("Niveau", back_populates="seances")
    presences = relationship("Presence", back_populates="seance", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Seance {self.numero_seance} - {self.titre}>"
