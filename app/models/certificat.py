"""
Model: Certificat
Certificat de fin de formation
"""
from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Certificat(Base):
    """
    Table: certificats
    Certificats délivrés à la fin d'une formation
    UNIQUE: inscription_id (un seul certificat par inscription)
    """
    __tablename__ = "certificats"

    id = Column(Integer, primary_key=True, index=True)
    inscription_id = Column(Integer, ForeignKey("inscriptions.id"), nullable=False, unique=True, index=True)
    numero_certificat = Column(String(50), nullable=False, unique=True, index=True)
    date_generation = Column(Date, nullable=False, default=datetime.now().date)
    genere_par = Column(String(100), nullable=True)

    # Relationships
    inscription = relationship("Inscription", back_populates="certificat")

    def __repr__(self):
        return f"<Certificat num={self.numero_certificat}>"
