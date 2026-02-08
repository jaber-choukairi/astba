"""Model: Presence
Enregistrement de présence/absence d'un élève à une séance
"""
from sqlalchemy import Column, Integer, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Presence(Base):
    """
    Table: presences
    Enregistrement de présence/absence
    Unique constraint: Un élève ne peut avoir qu'une présence par séance
    """
    __tablename__ = "presences"

    id = Column(Integer, primary_key=True, index=True)
    inscription_id = Column(Integer, ForeignKey("inscriptions.id"), nullable=False, index=True)
    seance_id = Column(Integer, ForeignKey("seances.id"), nullable=False, index=True)
    enregistre_par_id = Column(Integer, ForeignKey("formateurs.id"), nullable=True, index=True)
    present = Column(Boolean, nullable=False)  # True = présent, False = absent
    date_enregistrement = Column(DateTime, nullable=True, default=datetime.utcnow)
    rattrapage = Column(Boolean, nullable=True, default=False)  # TRUE si rattrapage validé
    commentaire = Column(Text, nullable=True)

    # Relationships
    inscription = relationship("Inscription", back_populates="presences")
    seance = relationship("Seance", back_populates="presences")
    enregistre_par_formateur = relationship("Formateur", back_populates="presences")

    def __repr__(self):
        return f"<Presence inscription={self.inscription_id} seance={self.seance_id} present={self.present}>"
