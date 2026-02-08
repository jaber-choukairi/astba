"""
User model module - Correspond à la table existante
"""
from sqlalchemy import Column, Integer, String, DateTime, Enum, Boolean
from datetime import datetime
from app.database import Base

class User(Base):
    """User model - correspond à la table 'utilisateurs'"""
    __tablename__ = "utilisateurs"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    mot_de_passe = Column(String(255), nullable=False)
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/models/user.py
    role = Column(Enum('formateur', 'chef_formation', 'admin', 'responsable'), nullable=False)
=======
    role = Column(Enum('formateur', 'chef_formation', 'admin'), nullable=False)
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/models/user.py
    date_inscription = Column(DateTime, default=datetime.utcnow)
    actif = Column(Boolean, default=True)
    
    # Propriétés pour compatibilité avec l'ancien code
    @property
    def username(self):
        return self.email
    
    @property
    def full_name(self):
        return f"{self.prenom} {self.nom}"
    
    @property
    def hashed_password(self):
        return self.mot_de_passe
    
    @property
    def is_active(self):
        return self.actif
    
    @property
    def created_at(self):
        return self.date_inscription
