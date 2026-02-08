"""
Models package - exports all database models
"""
from app.models.user import User
from app.models.formateur import Formateur
from app.models.formation import Formation
from app.models.eleve import Eleve
from app.models.niveau import Niveau
from app.models.presence import Presence
from app.models.seance import Seance
from app.models.certificat import Certificat
from app.models.inscription import Inscription

__all__ = [
    "User",
    "Formateur",
    "Formation",
    "Eleve",
    "Niveau",
    "Presence",
    "Seance",
    "Certificat",
    "Inscription",
]
