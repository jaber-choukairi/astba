"""
ASTBA Formateur Router - Version Corrigée et Simplifiée
========================================================
✅ Logique métier pédagogique correcte
✅ Authentification temporaire (formateur_id = 1)
✅ Endpoints épurés et fonctionnels
✅ Une présence par élève/séance
✅ Rattrapage géré correctement
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from typing import List, Optional
from datetime import date, datetime

from app.database import get_db
from app.models import (
    Formation, Niveau, Seance, Inscription, Presence, 
    Eleve, Certificat, Formateur
)
from app.schemas import (
    FormationResponse,
    FormationCreate,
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

# =========================================
# ROUTER & CONSTANTS
# =========================================

router = APIRouter(prefix="/api/formateur", tags=["formateur"])

FORMATEUR_ID_CONNECTE = 1  # Temporaire - hardcoded

# =========================================
# 🔐 HELPERS
# =========================================

def get_formateur_connecte(db: Session) -> Formateur:
    """Récupérer le formateur connecté (hardcoded pour MVP)"""
    formateur = db.query(Formateur).filter(Formateur.id == FORMATEUR_ID_CONNECTE).first()
    
    if not formateur:
        # Auto-créer pour le développement
        formateur = Formateur(
            id=FORMATEUR_ID_CONNECTE,
            nom="Belhaj",
            prenom="Karim",
            email="karim.belhaj@astba.tn",
            telephone="98765432",
            specialite="Robotique & Mécatronique",
            date_embauche=date(2023, 9, 1),
            actif=True
        )
        db.add(formateur)
        db.commit()
        db.refresh(formateur)
    
    return formateur


def verify_formation_belongs(db: Session, formation_id: int, formateur_id: int) -> Formation:
    """Vérifier que la formation appartient au formateur (sécurité)"""
    formation = db.query(Formation).filter(
        and_(
            Formation.id == formation_id,
            Formation.formateur_id == formateur_id
        )
    ).first()
    
    if not formation:
        raise HTTPException(
            status_code=404,
            detail="Formation non trouvée ou accès non autorisé"
        )
    return formation


def calculate_presence_rate(db: Session, inscription_id: int) -> float:
    """Calculer le taux de présence (Présent + Rattrapage) / Total"""
    total = db.query(func.count(Presence.id))\
        .filter(Presence.inscription_id == inscription_id)\
        .scalar() or 0
    
    if total == 0:
        return 0.0
    
    presents = db.query(func.count(Presence.id))\
        .filter(
            and_(
                Presence.inscription_id == inscription_id,
                or_(Presence.present == True, Presence.rattrapage == True)
            )
        ).scalar() or 0
    
    return round((presents / total) * 100, 1)


def get_niveaux_valides(db: Session, inscription_id: int) -> tuple:
    """Compter les niveaux validés (6/6 présences) et retourner la progression"""
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        return 0, []
    
    formation = inscription.formation
    niveaux = db.query(Niveau)\
        .filter(Niveau.formation_id == formation.id)\
        .order_by(Niveau.numero_niveau).all()
    
    niveaux_progress = []
    nombre_valides = 0
    
    for niveau in niveaux:
        seances = db.query(Seance).filter(Seance.niveau_id == niveau.id).all()
        nombre_seances = len(seances)
        
        presences = db.query(Presence)\
            .join(Seance, Presence.seance_id == Seance.id)\
            .filter(
                and_(
                    Presence.inscription_id == inscription_id,
                    Seance.niveau_id == niveau.id
                )
            ).all()
        
        nombre_presentes = sum(1 for p in presences if p.present or p.rattrapage)
        nombre_absentes = len(presences) - nombre_presentes
        nombre_rattrappages = sum(1 for p in presences if p.rattrapage)
        
        valide = nombre_presentes == 6
        
        niveaux_progress.append({
            "numero_niveau": niveau.numero_niveau,
            "nom": niveau.nom,
            "nombre_seances": nombre_seances,
            "nombre_presentes": nombre_presentes,
            "nombre_absentes": nombre_absentes,
            "nombre_rattrappages": nombre_rattrappages,
            "valide": valide
        })
        
        if valide:
            nombre_valides += 1
    
    return nombre_valides, niveaux_progress


# =========================================
# 📚 UC-F1: FORMATIONS DU FORMATEUR
# =========================================

@router.get("/formations", response_model=List[FormationResponse])
async def list_formations(db: Session = Depends(get_db)):
    """UC-F1: Lister les formations affectées au formateur"""
    formateur = get_formateur_connecte(db)
    
    formations = db.query(Formation)\
        .filter(
            and_(
                Formation.formateur_id == formateur.id,
                Formation.active == True
            )
        ).all()
    
    return formations


@router.post("/formations", response_model=FormationResponse)
async def create_formation(
    formation: FormationCreate,
    db: Session = Depends(get_db)
):
    """Créer une nouvelle formation"""
    formateur = get_formateur_connecte(db)
    
    # Créer la formation
    new_formation = Formation(
        nom=formation.nom,
        description=formation.description,
        formateur_id=formateur.id,
        active=True
    )
    
    db.add(new_formation)
    db.commit()
    db.refresh(new_formation)
    
    return new_formation


@router.put("/formations/{formation_id}", response_model=FormationResponse)
async def update_formation(
    formation_id: int,
    formation: FormationCreate,
    db: Session = Depends(get_db)
):
    """Modifier une formation existante"""
    formateur = get_formateur_connecte(db)
    
    # Vérifier que la formation appartient au formateur
    existing = verify_formation_belongs(db, formation_id, formateur.id)
    
    # Mettre à jour les champs
    existing.nom = formation.nom
    existing.description = formation.description
    
    db.commit()
    db.refresh(existing)
    
    return existing


@router.delete("/formations/{formation_id}")
async def delete_formation(formation_id: int, db: Session = Depends(get_db)):
    """Supprimer une formation (désactivation)"""
    formateur = get_formateur_connecte(db)
    
    # Vérifier que la formation appartient au formateur
    formation = verify_formation_belongs(db, formation_id, formateur.id)
    
    # Désactiver la formation (soft delete)
    formation.active = False
    db.commit()
    
    return {"success": True, "message": "Formation supprimée avec succès"}


# =========================================
# � GET ACTIVE SESSION
# =========================================

@router.get("/sessions/active", response_model=Optional[SeanceResponse])
async def get_active_session(db: Session = Depends(get_db)):
    """Récupérer la séance active la plus récente du formateur"""
    formateur = get_formateur_connecte(db)
    
    # Récupérer la séance la plus récente avec une date prévue à aujourd'hui ou dans le futur
    today = date.today()
    
    seance = db.query(Seance)\
        .join(Niveau)\
        .join(Formation)\
        .filter(
            and_(
                Formation.formateur_id == formateur.id,
                Seance.date_prevue >= today
            )
        )\
        .order_by(Seance.date_prevue.asc())\
        .first()
    
    return seance if seance else None


# =========================================
# �📖 UC-F2: ÉLÈVES D'UNE FORMATION
# =========================================

@router.get("/formations/{formation_id}/eleves", response_model=List[EleveListItemResponse])
async def list_eleves_formation(formation_id: int, db: Session = Depends(get_db)):
    """UC-F2: Lister les élèves inscrits à une formation"""
    formateur = get_formateur_connecte(db)
    verify_formation_belongs(db, formation_id, formateur.id)
    
    inscriptions = db.query(Inscription)\
        .filter(Inscription.formation_id == formation_id).all()
    
    result = []
    for ins in inscriptions:
        eleve = ins.eleve
        presence_rate = calculate_presence_rate(db, ins.id)
        
        total_presences = db.query(func.count(Presence.id))\
            .filter(Presence.inscription_id == ins.id).scalar() or 0
        
        result.append(EleveListItemResponse(
            id=eleve.id,
            inscription_id=ins.id,
            nom=eleve.nom,
            prenom=eleve.prenom,
            email=eleve.email,
            formation_id=formation_id,
            formation_nom="Formation",
            statut=ins.statut,
            nombre_seances_total=total_presences,
            nombre_seances_presentes=int((presence_rate / 100 * total_presences) if total_presences > 0 else 0),
            taux_presence=presence_rate
        ))
    
    return result


# =========================================
# 📋 UC-F3: FICHE COMPLÈTE ÉLÈVE
# =========================================

@router.get("/eleves/{inscription_id}", response_model=EleveFicheCompieteResponse)
async def get_eleve_fiche(inscription_id: int, db: Session = Depends(get_db)):
    """UC-F3: Fiche complète d'un élève avec progression"""
    formateur = get_formateur_connecte(db)
    
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        raise HTTPException(404, "Inscription non trouvée")
    
    verify_formation_belongs(db, inscription.formation_id, formateur.id)
    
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
        taux_presence_global=presence_rate
    )


# =========================================
# 🎓 UC-F4: NIVEAUX D'UNE FORMATION
# =========================================

@router.get("/formations/{formation_id}/niveaux", response_model=List[NiveauResponse])
async def list_niveaux_formation(formation_id: int, db: Session = Depends(get_db)):
    """UC-F4: Lister les niveaux d'une formation"""
    formateur = get_formateur_connecte(db)
    verify_formation_belongs(db, formation_id, formateur.id)
    
    niveaux = db.query(Niveau)\
        .filter(Niveau.formation_id == formation_id)\
        .order_by(Niveau.numero_niveau).all()
    
    return niveaux


# =========================================
# ⏰ UC-F5: SÉANCES D'UN NIVEAU
# =========================================

@router.get("/niveaux/{niveau_id}/seances", response_model=List[SeanceResponse])
async def list_seances_niveau(niveau_id: int, db: Session = Depends(get_db)):
    """UC-F5: Lister les séances d'un niveau"""
    niveau = db.query(Niveau).filter(Niveau.id == niveau_id).first()
    if not niveau:
        raise HTTPException(404, "Niveau non trouvé")
    
    formateur = get_formateur_connecte(db)
    verify_formation_belongs(db, niveau.formation_id, formateur.id)
    
    seances = db.query(Seance)\
        .filter(Seance.niveau_id == niveau_id)\
        .order_by(Seance.numero_seance).all()
    
    return seances


# =========================================
# ✅ UC-F6: PRISE DE PRÉSENCE
# =========================================

@router.get("/sessions/active")
async def get_active_session(
    formation_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """
    DÉTECTION AUTOMATIQUE: Retourne la séance active du jour
    + liste des élèves + leurs présences actuelles
    """
    formateur = get_formateur_connecte(db)
    today = date.today()
    
    if formation_id:
        verify_formation_belongs(db, formation_id, formateur.id)
        formations = [db.query(Formation).filter(Formation.id == formation_id).first()]
    else:
        formations = db.query(Formation)\
            .filter(
                and_(
                    Formation.formateur_id == formateur.id,
                    Formation.active == True
                )
            ).all()
    
    if not formations:
        raise HTTPException(404, "Aucune formation trouvée")
    
    seance_active = None
    for formation in formations:
        for niveau in formation.niveaux:
            seance = db.query(Seance)\
                .filter(
                    and_(
                        Seance.niveau_id == niveau.id,
                        Seance.date_prevue == today
                    )
                ).first()
            
            if seance:
                seance_active = seance
                break
        if seance_active:
            break
    
    if not seance_active:
        raise HTTPException(404, "Aucune séance prévue aujourd'hui")
    
    formation = seance_active.niveau.formation
    inscriptions = db.query(Inscription)\
        .filter(Inscription.formation_id == formation.id).all()
    
    eleves_data = []
    for ins in inscriptions:
        presence = db.query(Presence)\
            .filter(
                and_(
                    Presence.inscription_id == ins.id,
                    Presence.seance_id == seance_active.id
                )
            ).first()
        
        status = "non_enregistre"
        if presence:
            if presence.present:
                status = "present"
            elif presence.rattrapage:
                status = "rattrapage"
            else:
                status = "absent"
        
        eleves_data.append({
            "inscription_id": ins.id,
            "eleve_id": ins.eleve.id,
            "nom": ins.eleve.nom,
            "prenom": ins.eleve.prenom,
            "presence_status": status,
            "commentaire": presence.commentaire if presence else ""
        })
    
    return {
        "seance": {
            "id": seance_active.id,
            "titre": seance_active.titre,
            "date": seance_active.date_prevue,
            "niveau": seance_active.niveau.nom,
            "formation_id": formation.id,
            "formation_nom": formation.nom
        },
        "eleves": eleves_data
    }


@router.get("/seances/{seance_id}/eleves")
async def get_eleves_seance(seance_id: int, db: Session = Depends(get_db)):
    """Obtenir les élèves pour une séance spécifique"""
    formateur = get_formateur_connecte(db)
    
    seance = db.query(Seance).filter(Seance.id == seance_id).first()
    if not seance:
        raise HTTPException(404, "Séance introuvable")
    
    verify_formation_belongs(db, seance.niveau.formation_id, formateur.id)
    
    inscriptions = db.query(Inscription)\
        .filter(Inscription.formation_id == seance.niveau.formation_id).all()
    
    eleves_data = []
    for ins in inscriptions:
        presence = db.query(Presence)\
            .filter(
                and_(
                    Presence.inscription_id == ins.id,
                    Presence.seance_id == seance.id
                )
            ).first()
        
        status = "non_enregistre"
        if presence:
            if presence.present:
                status = "present"
            elif presence.rattrapage:
                status = "rattrapage"
            else:
                status = "absent"
        
        eleves_data.append({
            "inscription_id": ins.id,
            "eleve_id": ins.eleve.id,
            "nom": ins.eleve.nom,
            "prenom": ins.eleve.prenom,
            "email": ins.eleve.email,
            "presence_status": status,
            "rattrapage": presence.rattrapage if presence else False,
            "commentaire": presence.commentaire if presence else ""
        })
    
    return eleves_data


@router.post("/presences/batch")
async def save_presences_batch(data: dict, db: Session = Depends(get_db)):
    """
    ENREGISTREMENT BATCH: Sauvegarde la liste complète de présence d'une séance
    """
    formateur = get_formateur_connecte(db)
    
    seance_id = data.get("seance_id")
    if not seance_id:
        raise HTTPException(400, "seance_id requis")
    
    seance = db.query(Seance).filter(Seance.id == seance_id).first()
    if not seance:
        raise HTTPException(404, "Séance introuvable")
    
    verify_formation_belongs(db, seance.niveau.formation_id, formateur.id)
    
    presences_list = data.get("presences", [])
    stats = {"created": 0, "updated": 0}
    
    for item in presences_list:
        ins_id = item.get("inscription_id")
        if not ins_id:
            continue
        
        inscription = db.query(Inscription).filter(Inscription.id == ins_id).first()
        if not inscription or inscription.formation_id != seance.niveau.formation_id:
            continue
        
        is_present = item.get("present", False)
        is_rattrapage = item.get("rattrapage", False)
        comment = item.get("commentaire", "")
        
        if is_rattrapage:
            is_present = True
        
        presence = db.query(Presence)\
            .filter(
                and_(
                    Presence.inscription_id == ins_id,
                    Presence.seance_id == seance_id
                )
            ).first()
        
        if presence:
            presence.present = is_present
            presence.rattrapage = is_rattrapage
            presence.commentaire = comment
            presence.date_enregistrement = datetime.now()
            presence.enregistre_par_id = formateur.id
            stats["updated"] += 1
        else:
            new_presence = Presence(
                inscription_id=ins_id,
                seance_id=seance_id,
                present=is_present,
                rattrapage=is_rattrapage,
                commentaire=comment,
                date_enregistrement=datetime.now(),
                enregistre_par_id=formateur.id
            )
            db.add(new_presence)
            stats["created"] += 1
    
    db.commit()
    return {"success": True, "stats": stats}


# =========================================
# ✏️ UC-F7: MODIFIER PRÉSENCE
# =========================================

@router.put("/presence/{presence_id}", response_model=PresenceResponse)
async def update_presence(
    presence_id: int,
    data: PresenceUpdate,
    db: Session = Depends(get_db)
):
    """UC-F7: Modifier une présence existante"""
    formateur = get_formateur_connecte(db)
    
    presence = db.query(Presence).filter(Presence.id == presence_id).first()
    if not presence:
        raise HTTPException(404, "Présence non trouvée")
    
    seance = presence.seance
    verify_formation_belongs(db, seance.niveau.formation_id, formateur.id)
    
    if data.present is not None:
        presence.present = data.present
    if data.rattrapage is not None:
        presence.rattrapage = data.rattrapage
    if data.commentaire is not None:
        presence.commentaire = data.commentaire
    
    presence.date_enregistrement = datetime.now()
    presence.enregistre_par_id = formateur.id
    
    db.commit()
    db.refresh(presence)
    return presence


# =========================================
# 🔄 UC-F8: RATTRAPAGE
# =========================================

@router.patch("/presence/{presence_id}/rattrapage")
async def mark_rattrapage(presence_id: int, db: Session = Depends(get_db)):
    """UC-F8: Marquer une séance comme rattrapée"""
    formateur = get_formateur_connecte(db)
    
    presence = db.query(Presence).filter(Presence.id == presence_id).first()
    if not presence:
        raise HTTPException(404, "Présence non trouvée")
    
    seance = presence.seance
    verify_formation_belongs(db, seance.niveau.formation_id, formateur.id)
    
    presence.present = True
    presence.rattrapage = True
    presence.date_enregistrement = datetime.now()
    presence.enregistre_par_id = formateur.id
    
    db.commit()
    
    return {"success": True}


# =========================================
# 📝 UC-F9: SÉANCES MANQUÉES
# =========================================

@router.get("/eleves/{inscription_id}/seances-manquees")
async def get_seances_manquees(inscription_id: int, db: Session = Depends(get_db)):
    """UC-F9: Lister les séances manquées (absences non rattrapées)"""
    formateur = get_formateur_connecte(db)
    
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        raise HTTPException(404, "Inscription non trouvée")
    
    verify_formation_belongs(db, inscription.formation_id, formateur.id)
    
    formation = inscription.formation
    niveaux = db.query(Niveau).filter(Niveau.formation_id == formation.id).all()
    
    all_seances = []
    for niveau in niveaux:
        seances = db.query(Seance).filter(Seance.niveau_id == niveau.id).all()
        all_seances.extend(seances)
    
    manquees = []
    for seance in all_seances:
        presence = db.query(Presence)\
            .filter(
                and_(
                    Presence.inscription_id == inscription_id,
                    Presence.seance_id == seance.id
                )
            ).first()
        
        if not presence or (not presence.present and not presence.rattrapage):
            manquees.append({
                "seance_id": seance.id,
                "niveau_id": seance.niveau_id,
                "numero_seance": seance.numero_seance,
                "titre": seance.titre,
                "date_prevue": seance.date_prevue
            })
    
    return {"seances_manquees": manquees, "nombre": len(manquees)}


# =========================================
# 📊 UC-F10: HISTORIQUE PRÉSENCES
# =========================================

@router.get("/eleves/{inscription_id}/presences", response_model=List[PresenceHistoriqueResponse])
async def get_historique_presences(
    inscription_id: int,
    limit: Optional[int] = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """UC-F10: Historique complet des présences d'un élève"""
    formateur = get_formateur_connecte(db)
    
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        raise HTTPException(404, "Inscription non trouvée")
    
    verify_formation_belongs(db, inscription.formation_id, formateur.id)
    
    presences = db.query(Presence)\
        .join(Seance, Presence.seance_id == Seance.id)\
        .filter(Presence.inscription_id == inscription_id)\
        .order_by(Presence.date_enregistrement.desc())\
        .limit(limit).all()
    
    result = []
    for p in presences:
        seance = p.seance
        niveau = seance.niveau
        result.append(PresenceHistoriqueResponse(
            id=p.id,
            seance_id=seance.id,
            numero_seance=seance.numero_seance,
            titre_seance=seance.titre,
            niveau_num=niveau.numero_niveau,
            date_prevue=seance.date_prevue,
            present=p.present,
            rattrapage=p.rattrapage,
            date_enregistrement=p.date_enregistrement,
            commentaire=p.commentaire
        ))
    
    return result


# =========================================
# 📅 BONUS: AGENDA DU JOUR
# =========================================

@router.get("/seances/today")
async def get_seances_today(db: Session = Depends(get_db)):
    """Retourner l'agenda de toutes les séances du jour"""
    formateur = get_formateur_connecte(db)
    today = date.today()
    
    formations = db.query(Formation)\
        .filter(
            and_(
                Formation.formateur_id == formateur.id,
                Formation.active == True
            )
        ).all()
    
    if not formations:
        return []
    
    result = []
    for formation in formations:
        for niveau in formation.niveaux:
            seances = db.query(Seance)\
                .filter(
                    and_(
                        Seance.niveau_id == niveau.id,
                        Seance.date_prevue == today
                    )
                ).all()
            
            for seance in seances:
                inscriptions = db.query(Inscription)\
                    .filter(Inscription.formation_id == formation.id).all()
                
                eleves_list = []
                for ins in inscriptions:
                    presence = db.query(Presence)\
                        .filter(
                            and_(
                                Presence.inscription_id == ins.id,
                                Presence.seance_id == seance.id
                            )
                        ).first()
                    
                    status = "non_enregistre"
                    if presence:
                        if presence.present:
                            status = "present"
                        elif presence.rattrapage:
                            status = "rattrapage"
                        else:
                            status = "absent"
                    
                    eleves_list.append({
                        "inscription_id": ins.id,
                        "eleve_id": ins.eleve.id,
                        "nom": ins.eleve.nom,
                        "prenom": ins.eleve.prenom,
                        "presence_status": status
                    })
                
                result.append({
                    "formation_id": formation.id,
                    "formation_nom": formation.nom,
                    "niveau_id": niveau.id,
                    "niveau_nom": niveau.nom,
                    "seance": {
                        "id": seance.id,
                        "numero_seance": seance.numero_seance,
                        "titre": seance.titre,
                        "date_prevue": seance.date_prevue.isoformat()
                    },
                    "eleves": eleves_list,
                    "total_eleves": len(eleves_list)
                })
    
    return result


# =========================================
# 📋 DIRECTORY: TOUS LES ÉLÈVES
# =========================================

@router.get("/eleves")
async def get_all_eleves(db: Session = Depends(get_db)):
    """Annuaire de tous les élèves du formateur"""
    formateur = get_formateur_connecte(db)
    
    formations = db.query(Formation)\
        .filter(Formation.formateur_id == formateur.id).all()
    
    formation_ids = [f.id for f in formations]
    
    inscriptions = db.query(Inscription)\
        .filter(Inscription.formation_id.in_(formation_ids)).all()
    
    result = []
    seen_eleves = set()
    
    for ins in inscriptions:
        eleve = ins.eleve
        
        if eleve.id in seen_eleves:
            continue
        seen_eleves.add(eleve.id)
        
        result.append({
            "id": eleve.id,
            "nom": eleve.nom,
            "prenom": eleve.prenom,
            "email": eleve.email,
            "telephone": eleve.telephone,
            "date_naissance": eleve.date_naissance.isoformat() if eleve.date_naissance else None,
            "adresse": eleve.adresse,
            "actif": eleve.actif,
            "formations": [
                {
                    "formation_id": i.formation.id,
                    "formation_nom": i.formation.nom,
                    "statut": i.statut
                }
                for i in eleve.inscriptions
            ]
        })
    
    return result
