"""
Pydantic Schemas pour ASTBA
Validation et sérialisation des données API
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import date, datetime
from enum import Enum


# ===== ENUMS =====
class StatutInscription(str, Enum):
    en_cours = "en_cours"
    terminee = "terminee"
    abandonnee = "abandonnee"


# ===== ELEVE =====
class EleveBase(BaseModel):
    nom: str
    prenom: str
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


# ===== FORMATION =====
class FormationBase(BaseModel):
    nom: str
    description: Optional[str] = None


class FormationCreate(FormationBase):
    pass


class FormationResponse(FormationBase):
    id: int
    date_creation: date
    active: bool

    class Config:
        from_attributes = True


# ===== NIVEAU =====
class NiveauBase(BaseModel):
    numero_niveau: int  # 1, 2, 3, 4
    nom: str
    formation_id: int


class NiveauCreate(NiveauBase):
    pass


class NiveauResponse(NiveauBase):
    id: int

    class Config:
        from_attributes = True


# ===== SEANCE =====
class SeanceBase(BaseModel):
    numero_seance: int
    titre: Optional[str] = None
    description: Optional[str] = None
    date_prevue: Optional[date] = None
    duree_minutes: Optional[int] = 120


class SeanceCreate(SeanceBase):
    niveau_id: int


class SeanceResponse(SeanceCreate):
    id: int

    class Config:
        from_attributes = True


# ===== INSCRIPTION =====
class InscriptionBase(BaseModel):
    eleve_id: int
    formation_id: int


class InscriptionCreate(InscriptionBase):
    pass


class InscriptionResponse(InscriptionBase):
    id: int
    date_inscription: date
    statut: StatutInscription

    class Config:
        from_attributes = True


# ===== PRESENCE =====
class PresenceBase(BaseModel):
    inscription_id: int
    seance_id: int
    present: bool
    rattrapage: Optional[bool] = False
    commentaire: Optional[str] = None


class PresenceCreate(PresenceBase):
    pass


class PresenceUpdate(BaseModel):
    present: Optional[bool] = None
    rattrapage: Optional[bool] = None
    commentaire: Optional[str] = None


class PresenceResponse(PresenceBase):
    id: int
    date_enregistrement: Optional[datetime]

    class Config:
        from_attributes = True


# ===== CERTIFICAT =====
class CertificatBase(BaseModel):
    inscription_id: int
    numero_certificat: str


class CertificatCreate(CertificatBase):
    genere_par: Optional[str] = None


class CertificatResponse(CertificatBase):
    id: int
    date_generation: date
    genere_par: Optional[str]

    class Config:
        from_attributes = True


# ===== USE CASES RESPONSE SCHEMAS =====

class EleveListItemResponse(BaseModel):
    """Pour UC-F2: Lister élèves avec stats"""
    id: int
    inscription_id: int
    nom: str
    prenom: str
    email: Optional[str]
    formation_id: int
    formation_nom: str
    statut: StatutInscription
    nombre_seances_total: int
    nombre_seances_presentes: int
    taux_presence: float  # pourcentage

    class Config:
        from_attributes = True


class NiveauProgressResponse(BaseModel):
    """Progression d'un élève dans un niveau"""
    numero_niveau: int
    nom: str
    nombre_seances: int
    nombre_presentes: int
    nombre_absentes: int
    nombre_rattrappages: int
    valide: bool  # True si 6/6 présentes


class EleveFicheCompieteResponse(BaseModel):
    """UC-F3: Fiche complète d'un élève"""
    id: int
    nom: str
    prenom: str
    email: Optional[str]
    telephone: Optional[str]
    adresse: Optional[str]
    date_naissance: Optional[date]
    inscription_id: int
    formation_id: int
    formation_nom: str
    statut: StatutInscription
    niveaux_progress: List[NiveauProgressResponse]
    niveaux_valides: int  # 0-4
    taux_presence_global: float


class PresenceHistoriqueResponse(BaseModel):
    """UC-F10: Historique des présences"""
    id: int
    seance_id: int
    numero_seance: int
    titre_seance: Optional[str]
    niveau_num: int
    date_prevue: Optional[date]
    present: bool
    rattrapage: bool
    date_enregistrement: Optional[datetime]
    commentaire: Optional[str]


class ErrorResponse(BaseModel):
    """Réponse d'erreur standard"""
    detail: str
    error_code: Optional[str] = None


class PresenceUpdate(BaseModel):
    """Mettre à jour une présence"""
    present: Optional[bool] = None
    justified_absence: Optional[bool] = None
    status: Optional[str] = None
    notes: Optional[str] = None


class PresenceResponse(PresenceBase):
    """Réponse avec détails présence"""
    id: int
    inscription_id: int
    seance_id: int
    date_recorded: datetime
    rattrapage_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class EleveInscriptionResponse(BaseModel):
    """Élève inscrit à une séance (UC-F2)"""
    inscription_id: int
    eleve_id: int
    eleve_nom: str
    eleve_prenom: str
    matricule: str
    niveau_actuel: int
    presence_status: str  # "present", "absent", "justified", "makeup"


class SeanceMissedResponse(BaseModel):
    """Séance manquée à rattraper (UC-F7)"""
    presence_id: int
    inscription_id: int
    eleve_nom: str
    eleve_prenom: str
    seance_titre: str
    seance_date: Optional[date] = None
    niveau_numero: int
    formation_titre: str
    jours_ecoules: int


class RattrapageRegisterRequest(BaseModel):
    """Demande enregistrement rattrapage (UC-F8)"""
    inscription_id: int
    seance_id: int
    rattrapage_date: date
    notes: Optional[str] = None


class NiveauValidationResponse(BaseModel):
    """Réponse validation niveau"""
    niveau_id: int
    complete: bool
    seances_attended: int
    seances_total: int
    progress: str


class PresenceStatsResponse(BaseModel):
    """Stats présence pour une inscription"""
    inscription_id: int
    total_seances: int
    seances_presentes: int
    seances_absentes: int
    taux_presence: float
    niveaux_valides: int
    formation_complete: bool
    statut: str


class APIResponse(BaseModel):
    """Generic API response wrapper"""
    success: bool
    message: str
    data: Optional[Any] = None
    error: Optional[str] = None



