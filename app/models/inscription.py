"""Model: Inscription
Enregistrement d'un élève dans une formation
"""
from sqlalchemy import Column, Integer, Date, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Inscription(Base):
    """
    Table: inscriptions
    Enregistrement d'un élève dans une formation
    Enum statut: en_cours, terminee, abandonnee
    """
    __tablename__ = "inscriptions"

    id = Column(Integer, primary_key=True, index=True)
    eleve_id = Column(Integer, ForeignKey("eleves.id"), nullable=False, index=True)
    formation_id = Column(Integer, ForeignKey("formations.id"), nullable=False, index=True)
    date_inscription = Column(Date, nullable=False, default=datetime.now().date)
    statut = Column(Enum('en_cours', 'terminee', 'abandonnee'), nullable=True, default='en_cours')

    # Relationships
    eleve = relationship("Eleve", back_populates="inscriptions")
    formation = relationship("Formation", back_populates="inscriptions")
    presences = relationship("Presence", back_populates="inscription", cascade="all, delete-orphan")
    certificat = relationship("Certificat", back_populates="inscription", uselist=False)

    def __repr__(self):
        return f"<Inscription eleve_id={self.eleve_id} formation_id={self.formation_id}>"
