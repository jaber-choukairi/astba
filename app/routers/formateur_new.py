"""
ASTBA Formateur Router - Version Production
Implémente les 10 use cases formateur
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from typing import List, Optional
from datetime import date, datetime

from app.database import get_db
from app.models import Formation, Niveau, Seance, Inscription, Presence, Eleve, Certificat
from app.schemas import (
    FormationResponse,
    NiveauResponse,
    SeanceResponse,
    InscriptionResponse,
    PresenceCreate,
    PresenceUpdate,
    PresenceResponse,
    EleveListItemResponse,
    NiveauProgressResponse,
    EleveFicheCompieteResponse,
    PresenceHistoriqueResponse,
)

router = APIRouter(prefix="/api/formateur", tags=["formateur"])


# ===== HELPERS =====

def calculate_presence_rate(db: Session, inscription_id: int) -> float:
    """Calculer le taux de présence d'un élève"""
    total_seances = (
        db.query(func.count(Presence.id))
        .filter(Presence.inscription_id == inscription_id)
        .scalar()
    )
    if total_seances == 0:
        return 0.0

    presentes = (
        db.query(func.count(Presence.id))
        .filter(
            and_(
                Presence.inscription_id == inscription_id,
                or_(Presence.present == True, Presence.rattrapage == True),
            )
        )
        .scalar()
    )
    return (presentes / total_seances) * 100


def get_niveaux_valides(db: Session, inscription_id: int) -> tuple[int, List[dict]]:
    """
    Compter les niveaux validés (6/6 présences)
    Retourne: (nombre_valides, liste_progr ession_par_niveau)
    """
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        return 0, []

    formation = inscription.formation
    niveaux = db.query(Niveau).filter(Niveau.formation_id == formation.id).order_by(
        Niveau.numero_niveau
    ).all()

    niveaux_progress = []
    nombre_valides = 0

    for niveau in niveaux:
        seances = db.query(Seance).filter(Seance.niveau_id == niveau.id).all()
        nombre_seances = len(seances)

        presences = (
            db.query(Presence)
            .join(Seance, Presence.seance_id == Seance.id)
            .filter(
                and_(
                    Presence.inscription_id == inscription_id,
                    Seance.niveau_id == niveau.id,
                )
            )
            .all()
        )

        nombre_presentes = sum(
            1 for p in presences if p.present or p.rattrapage
        )
        nombre_absentes = len(presences) - nombre_presentes
        nombre_rattrappages = sum(1 for p in presences if p.rattrapage)

        valide = nombre_presentes == 6  # 6/6 obligatoire

        niveaux_progress.append(
            {
                "numero_niveau": niveau.numero_niveau,
                "nom": niveau.nom,
                "nombre_seances": nombre_seances,
                "nombre_presentes": nombre_presentes,
                "nombre_absentes": nombre_absentes,
                "nombre_rattrappages": nombre_rattrappages,
                "valide": valide,
            }
        )

        if valide:
            nombre_valides += 1

    return nombre_valides, niveaux_progress


# ===== UC-F1: FORMATIONS AFFECTÉES =====

@router.get("/formations", response_model=List[FormationResponse])
async def list_formations(db: Session = Depends(get_db)):
    """
    UC-F1: Voir les formations affectées au formateur
    """
    formations = db.query(Formation).filter(Formation.active == True).all()
    return formations


# ===== UC-F4: NIVEAUX D'UNE FORMATION =====

@router.get("/formations/{formation_id}/niveaux", response_model=List[NiveauResponse])
async def list_niveaux_formation(
    formation_id: int,
    db: Session = Depends(get_db)
):
    """
    UC-F4: Voir les niveaux d'une formation
    """
    formation = db.query(Formation).filter(Formation.id == formation_id).first()
    if not formation:
        raise HTTPException(status_code=404, detail="Formation non trouvée")

    niveaux = (
        db.query(Niveau)
        .filter(Niveau.formation_id == formation_id)
        .order_by(Niveau.numero_niveau)
        .all()
    )
    return niveaux


# ===== UC-F5: SÉANCES D'UN NIVEAU =====

@router.get("/niveaux/{niveau_id}/seances", response_model=List[SeanceResponse])
async def list_seances_niveau(
    niveau_id: int,
    db: Session = Depends(get_db)
):
    """
    UC-F5: Voir les séances d'un niveau (6 séances)
    """
    niveau = db.query(Niveau).filter(Niveau.id == niveau_id).first()
    if not niveau:
        raise HTTPException(status_code=404, detail="Niveau non trouvé")

    seances = (
        db.query(Seance)
        .filter(Seance.niveau_id == niveau_id)
        .order_by(Seance.numero_seance)
        .all()
    )
    return seances


# ===== UC-F2: ÉLÈVES INSCRITS À UNE FORMATION =====

@router.get("/formations/{formation_id}/eleves", response_model=List[EleveListItemResponse])
async def list_eleves_formation(
    formation_id: int,
    db: Session = Depends(get_db)
):
    """
    UC-F2: Voir les élèves inscrits à une formation avec stats
    """
    formation = db.query(Formation).filter(Formation.id == formation_id).first()
    if not formation:
        raise HTTPException(status_code=404, detail="Formation non trouvée")

    inscriptions = (
        db.query(Inscription)
        .filter(Inscription.formation_id == formation_id)
        .all()
    )

    result = []
    for insc in inscriptions:
        eleve = insc.eleve
        presence_rate = calculate_presence_rate(db, insc.id)

        total_presences = (
            db.query(func.count(Presence.id))
            .filter(Presence.inscription_id == insc.id)
            .scalar() or 0
        )

        result.append(
            EleveListItemResponse(
                id=eleve.id,
                inscription_id=insc.id,
                nom=eleve.nom,
                prenom=eleve.prenom,
                email=eleve.email,
                formation_id=formation_id,
                formation_nom=formation.nom,
                statut=insc.statut,
                nombre_seances_total=total_presences,
                nombre_seances_presentes=int(
                    (presence_rate / 100 * total_presences) if total_presences > 0 else 0
                ),
                taux_presence=presence_rate,
            )
        )

    return result


# ===== UC-F3: FICHE COMPLÈTE ÉLÈVE =====

@router.get("/eleves/{inscription_id}", response_model=EleveFicheCompieteResponse)
async def get_eleve_fiche(
    inscription_id: int,
    db: Session = Depends(get_db)
):
    """
    UC-F3: Voir la fiche complète d'un élève
    - Infos personnelles
    - Avancement par niveau
    - Stats globales
    """
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        raise HTTPException(status_code=404, detail="Inscription non trouvée")

    eleve = inscription.eleve
    formation = inscription.formation

    niveaux_valides, niveaux_progress = get_niveaux_valides(db, inscription_id)
    presence_rate = calculate_presence_rate(db, inscription_id)

    return EleveFicheCompieteResponse(
        id=eleve.id,
        nom=eleve.nom,
        prenom=eleve.prenom,
        email=eleve.email,
        telephone=eleve.telephone,
        adresse=eleve.adresse,
        date_naissance=eleve.date_naissance,
        inscription_id=inscription_id,
        formation_id=formation.id,
        formation_nom=formation.nom,
        statut=inscription.statut,
        niveaux_progress=[NiveauProgressResponse(**p) for p in niveaux_progress],
        niveaux_valides=niveaux_valides,
        taux_presence_global=presence_rate,
    )


# ===== UC-F6: ENREGISTRER PRÉSENCE =====

@router.post("/presence/enregistrer", response_model=PresenceResponse)
async def register_presence(
    data: PresenceCreate,
    db: Session = Depends(get_db)
):
    """
    UC-F6: Enregistrer une présence ou absence
    Crée ou met à jour une présence (unique par inscription + seance)
    """
    # Vérifications
    inscription = db.query(Inscription).filter(Inscription.id == data.inscription_id).first()
    if not inscription:
        raise HTTPException(status_code=404, detail="Inscription non trouvée")

    seance = db.query(Seance).filter(Seance.id == data.seance_id).first()
    if not seance:
        raise HTTPException(status_code=404, detail="Séance non trouvée")

    # Chercher une présence existante
    presence = (
        db.query(Presence)
        .filter(
            and_(
                Presence.inscription_id == data.inscription_id,
                Presence.seance_id == data.seance_id,
            )
        )
        .first()
    )

    if presence:
        # Mise à jour
        presence.present = data.present
        presence.rattrapage = data.rattrapage
        presence.commentaire = data.commentaire
        presence.date_enregistrement = datetime.now()
    else:
        # Création
        presence = Presence(
            inscription_id=data.inscription_id,
            seance_id=data.seance_id,
            present=data.present,
            rattrapage=data.rattrapage,
            commentaire=data.commentaire,
            date_enregistrement=datetime.now(),
        )
        db.add(presence)

    db.commit()
    db.refresh(presence)
    return presence


# ===== UC-F7: MODIFIER PRÉSENCE =====

@router.put("/presence/{presence_id}", response_model=PresenceResponse)
async def update_presence(
    presence_id: int,
    data: PresenceUpdate,
    db: Session = Depends(get_db)
):
    """
    UC-F7: Modifier une présence existante
    """
    presence = db.query(Presence).filter(Presence.id == presence_id).first()
    if not presence:
        raise HTTPException(status_code=404, detail="Présence non trouvée")

    if data.present is not None:
        presence.present = data.present
    if data.rattrapage is not None:
        presence.rattrapage = data.rattrapage
    if data.commentaire is not None:
        presence.commentaire = data.commentaire

    presence.date_enregistrement = datetime.now()
    db.commit()
    db.refresh(presence)
    return presence


# ===== UC-F8: RATTRAPER UNE SÉANCE =====

@router.post("/presence/rattraper")
async def register_rattrapage(
    inscription_id: int,
    seance_id: int,
    db: Session = Depends(get_db)
):
    """
    UC-F8: Rattraper une séance (marquer comme rattrapée)
    Logique:
    1. Chercher la présence pour cette inscription + seance
    2. Marquer rattrapage = TRUE et present = TRUE
    3. Vérifier si le niveau est validé (6/6)
    4. Si 4 niveaux validés -> Formation complète -> Générer certificat
    5. Mettre à jour statut inscription
    """
    # Vérifications
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        raise HTTPException(status_code=404, detail="Inscription non trouvée")

    seance = db.query(Seance).filter(Seance.id == seance_id).first()
    if not seance:
        raise HTTPException(status_code=404, detail="Séance non trouvée")

    # Chercher presence
    presence = (
        db.query(Presence)
        .filter(
            and_(
                Presence.inscription_id == inscription_id,
                Presence.seance_id == seance_id,
            )
        )
        .first()
    )

    if not presence:
        raise HTTPException(status_code=404, detail="Présence non trouvée pour cette séance")

    # Marquer comme rattrapage
    presence.present = True
    presence.rattrapage = True
    presence.date_enregistrement = datetime.now()

    # Vérifier validations niveaux
    niveaux_valides, _ = get_niveaux_valides(db, inscription_id)

    # Si 4 niveaux validés -> Formation complétée
    if niveaux_valides == 4:
        inscription.statut = "terminee"

        # Générer certificat (si n'existe pas)
        cert = db.query(Certificat).filter(Certificat.inscription_id == inscription_id).first()
        if not cert:
            cert = Certificat(
                inscription_id=inscription_id,
                numero_certificat=f"CERT-{inscription_id}-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                date_generation=date.today(),
                genere_par="system",
            )
            db.add(cert)

    db.commit()
    return {"success": True, "niveaux_valides": niveaux_valides}


# ===== UC-F9: SÉANCES MANQUÉES =====

@router.get("/eleves/{inscription_id}/seances-manquees")
async def get_seances_manquees(
    inscription_id: int,
    db: Session = Depends(get_db)
):
    """
    UC-F9: Voir les séances manquées à rattraper
    """
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        raise HTTPException(status_code=404, detail="Inscription non trouvée")

    # Toutes les séances des niveaux de cette formation
    formation = inscription.formation
    niveaux = db.query(Niveau).filter(Niveau.formation_id == formation.id).all()
    all_seances = []

    for niveau in niveaux:
        seances = db.query(Seance).filter(Seance.niveau_id == niveau.id).all()
        all_seances.extend(seances)

    # Parmi ces séances, trouver celles absentes (ou rattrapage pas validé)
    manquees = []
    for seance in all_seances:
        presence = (
            db.query(Presence)
            .filter(
                and_(
                    Presence.inscription_id == inscription_id,
                    Presence.seance_id == seance.id,
                )
            )
            .first()
        )

        # Absent OU présent mais pas rattrapage validé
        if not presence or (not presence.present and not presence.rattrapage):
            manquees.append(
                {
                    "seance_id": seance.id,
                    "niveau_id": seance.niveau_id,
                    "numero_seance": seance.numero_seance,
                    "titre": seance.titre,
                    "date_prevue": seance.date_prevue,
                }
            )

    return {"seances_manquees": manquees, "nombre": len(manquees)}


# ===== UC-F10: HISTORIQUE PRÉSENCES =====

@router.get("/eleves/{inscription_id}/presences", response_model=List[PresenceHistoriqueResponse])
async def get_historique_presences(
    inscription_id: int,
    limit: Optional[int] = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """
    UC-F10: Voir l'historique complet des présences
    Trié par date_enregistrement DESC (plus recent d'abord)
    """
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        raise HTTPException(status_code=404, detail="Inscription non trouvée")

    presences = (
        db.query(Presence)
        .join(Seance, Presence.seance_id == Seance.id)
        .filter(Presence.inscription_id == inscription_id)
        .order_by(Presence.date_enregistrement.desc())
        .limit(limit)
        .all()
    )

    result = []
    for p in presences:
        seance = p.seance
        niveau = seance.niveau
        result.append(
            PresenceHistoriqueResponse(
                id=p.id,
                seance_id=seance.id,
                numero_seance=seance.numero_seance,
                titre_seance=seance.titre,
                niveau_num=niveau.numero_niveau,
                date_prevue=seance.date_prevue,
                present=p.present,
                rattrapage=p.rattrapage,
                date_enregistrement=p.date_enregistrement,
                commentaire=p.commentaire,
            )
        )

    return result
