"""
Pydantic Schemas pour ASTBA
Request/Response models avec validation
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date, datetime
from enum import Enum


# ===== ENUMS =====
class StatutInscription(str, Enum):
    EN_COURS = "en_cours"
    TERMINEE = "terminee"
    ABANDONNEE = "abandonnee"


# ===== ELEVE SCHEMAS =====
class EleveBase(BaseModel):
    nom: str = Field(..., min_length=1, max_length=100)
    prenom: str = Field(..., min_length=1, max_length=100)
    date_naissance: Optional[date] = None
    email: Optional[str] = None
    telephone: Optional[str] = None
    adresse: Optional[str] = None


class EleveCreate(EleveBase):
    pass


class EleveResponse(EleveBase):
    id: int
    date_inscription: date
    actif: bool

    class Config:
        from_attributes = True


# ===== FORMATION SCHEMAS =====
class FormationBase(BaseModel):
    nom: str = Field(..., min_length=1, max_length=150)
    description: Optional[str] = None
    active: Optional[bool] = True


class FormationCreate(FormationBase):
    pass


class FormationResponse(FormationBase):
    id: int
    date_creation: date

    class Config:
        from_attributes = True


# ===== NIVEAU SCHEMAS =====
class NiveauBase(BaseModel):
    numero_niveau: int = Field(..., ge=1, le=4)
    nom: str = Field(..., min_length=1, max_length=100)


class NiveauCreate(NiveauBase):
    formation_id: int


class NiveauResponse(NiveauBase):
    id: int
    formation_id: int

    class Config:
        from_attributes = True


# ===== SEANCE SCHEMAS =====
class SeanceBase(BaseModel):
    numero_seance: int = Field(..., ge=1, le=6)
    titre: Optional[str] = None
    description: Optional[str] = None
    date_prevue: Optional[date] = None
    duree_minutes: Optional[int] = 120


class SeanceCreate(SeanceBase):
    niveau_id: int


class SeanceResponse(SeanceBase):
    id: int
    niveau_id: int

    class Config:
        from_attributes = True


# ===== INSCRIPTION SCHEMAS =====
class InscriptionBase(BaseModel):
    statut: Optional[StatutInscription] = StatutInscription.EN_COURS


class InscriptionCreate(InscriptionBase):
    eleve_id: int
    formation_id: int


class InscriptionResponse(InscriptionBase):
    id: int
    eleve_id: int
    formation_id: int
    date_inscription: date

    class Config:
        from_attributes = True


# ===== PRESENCE SCHEMAS =====
class PresenceBase(BaseModel):
    present: bool
    rattrapage: Optional[bool] = False
    commentaire: Optional[str] = None


class PresenceCreate(PresenceBase):
    inscription_id: int
    seance_id: int


class PresenceUpdate(BaseModel):
    present: bool
    rattrapage: Optional[bool] = False
    commentaire: Optional[str] = None


class PresenceResponse(PresenceBase):
    id: int
    inscription_id: int
    seance_id: int
    date_enregistrement: Optional[datetime]

    class Config:
        from_attributes = True


# ===== CERTIFICAT SCHEMAS =====
class CertificatBase(BaseModel):
    numero_certificat: str
    genere_par: Optional[str] = None


class CertificatCreate(CertificatBase):
    inscription_id: int


class CertificatResponse(CertificatBase):
    id: int
    inscription_id: int
    date_generation: date

    class Config:
        from_attributes = True


# ===== RESPONSE MODELS COMPLEXES =====
class EleveAvancement(BaseModel):
    """Progression d'un eleve dans une formation"""
    inscription_id: int
    eleve: EleveResponse
    formation: FormationResponse
    statut: StatutInscription
    niveaux_valides: int
    seances_valides: int
    taux_presence: float

    class Config:
        from_attributes = True


class NiveauProgressionDetail(BaseModel):
    """Detail de progression par niveau"""
    niveau: NiveauResponse
    seances_presentes: int
    seances_manquees: int
    progresse: float
    valide: bool


class EleveFicheComplete(BaseModel):
    """Fiche complete d'un eleve"""
    id: int
    eleve: EleveResponse
    formation: FormationResponse
    inscription: InscriptionResponse
    niveaux_progression: List[NiveauProgressionDetail]
    certificat: Optional[CertificatResponse] = None


class SeanceManquee(BaseModel):
    """Une seance manquee a rattraper"""
    seance_id: int
    niveau: NiveauResponse
    titre: Optional[str]
    date_prevue: Optional[date]
    date_manquee: datetime


class PresenceHistorique(BaseModel):
    """Enregistrement d'une presence dans l'historique"""
    id: int
    seance: SeanceResponse
    present: bool
    rattrapage: bool
    date_enregistrement: Optional[datetime]
    commentaire: Optional[str]



# ===== DASHBOARD SCHEMAS =====
class DashboardStats(BaseModel):
    total_eleves: int
    formations_actives: int
    niveaux_completes: int
    total_seances: int
    
    # Trends (optionnel - pour l'instant statique ou calculé)
    trend_eleves: str = "+0%"
    trend_formations: str = "+0"

# ===== FORMATION DETAILS SCHEMAS =====
class SeanceSimple(BaseModel):
    id: int
    titre: str
    status: str = "pending" # pending, completed

    class Config:
        from_attributes = True

class NiveauWithSeances(BaseModel):
    id: int
    nom: str
    description: Optional[str] = None
    seances: List[SeanceSimple]

    class Config:
        from_attributes = True

class FormationWithLevels(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    duration: int = 0
    levels: List[NiveauWithSeances]

    class Config:
        from_attributes = True

# ===== PRESENCE PAGE SCHEMAS =====
class SeanceEleve(BaseModel):
    inscription_id: int
    eleve_id: int
    nom: str
    prenom: str
    email: Optional[str] = None
    status: str = "absent" # present, absent, rattrapage

class SeanceElevesResponse(BaseModel):
    seance_id: int
    eleves: List[SeanceEleve]

class SeanceToday(BaseModel):
    id: int
    titre: str
    date_prevue: datetime
    start_time: str
    end_time: str
    formation_nom: str
    niveau_nom: str
    
    class Config:
        from_attributes = True

# ===== ERROR RESPONSES =====
class ErrorResponse(BaseModel):
    detail: str
    status_code: int


class HealthResponse(BaseModel):
    status: str
    message: str
    timestamp: datetime
