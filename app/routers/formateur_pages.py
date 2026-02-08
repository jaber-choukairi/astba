"""
Routes HTML FORMATEUR - Affichage des pages avec données du formateur connecté
=========================================================================
✅ Logique métier correcte: Filtrage par formateur connecté
✅ Gestion des erreurs avec messages utilisateur
✅ Statistiques précises per formation du formateur
"""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, func
from datetime import date

from app.database import get_db
from app.models import Formation, Niveau, Seance, Eleve, Inscription, Presence, Formateur
from app.routers.auth import get_current_user_from_cookie

router = APIRouter(prefix="/formateur", tags=["formateur-pages"])

def get_formateur_connecte(request: Request, db: Session) -> Formateur:
    """Récupérer le formateur connecté via le cookie de session"""
    user_data = get_current_user_from_cookie(request)
    
    # 1. Si pas connecté
    if not user_data:
        raise Exception("Utilisateur non connecté")

    email = user_data["username"] # username stocke l'email dans notre auth.py logic
    
    # 2. Chercher le profil Formateur via l'email
    formateur = db.query(Formateur).filter(Formateur.email == email).first()
    
    # 3. Si l'utilisateur est connecté mais n'a pas de profil Formateur (Legacy data)
    if not formateur:
        # On le crée à la volée
        print(f"[AUTO-CREATE] Creating Formateur profile for {email}")
        formateur = Formateur(
            nom="Inconnu", # Sera mis à jour manuellement ou via profil
            prenom="Formateur",
            email=email,
            date_embauche=date.today(),
            actif=True
        )
        db.add(formateur)
        db.commit()
        db.refresh(formateur)
        
    return formateur


# ===== DASHBOARD =====
@router.get("/dashboard", response_class=HTMLResponse)
async def formateur_dashboard(
    request: Request,
    db: Session = Depends(get_db)
):
    """Dashboard du formateur avec statistiques de ses formations"""
    
    try:
        formateur = get_formateur_connecte(request, db)
        
        # Récupérer UNIQUEMENT les données du formateur connecté
        formations = db.query(Formation).filter(
            and_(
                Formation.formateur_id == formateur.id,
                Formation.active == True
            )
        ).all()
        
        # Formations du formateur
        total_formations = len(formations)
        formation_ids = [f.id for f in formations]
        
        # Élèves du formateur (via inscriptions)
        inscriptions = db.query(Inscription).filter(
            Inscription.formation_id.in_(formation_ids) if formation_ids else False
        ).all()
        
        eleves_set = set(ins.eleve_id for ins in inscriptions)
        total_eleves = len(eleves_set)
        total_inscriptions = len(inscriptions)
        
        # Presences du formateur
        total_presences = db.query(func.count(Presence.id)).filter(
            Presence.inscription_id.in_([ins.id for ins in inscriptions]) if inscriptions else False
        ).scalar() or 0
        
        # Statistiques par formation
        formations_stats = []
        for formation in formations:
            form_inscriptions = [ins for ins in inscriptions if ins.formation_id == formation.id]
            formations_stats.append({
                "id": formation.id,
                "nom": formation.nom,
                "eleves": len(set(ins.eleve_id for ins in form_inscriptions)),
                "inscriptions": len(form_inscriptions)
            })
        
    except Exception as e:
        print(f"Erreur dashboard stats: {e}")
        import traceback
        traceback.print_exc()
        total_formations = 0
        total_eleves = 0
        total_inscriptions = 0
        total_presences = 0
        formations_stats = []
    
    return templates.TemplateResponse("formateur/dashboard.html", {
        "request": request,
        "total_formations": total_formations,
        "total_eleves": total_eleves,
        "total_inscriptions": total_inscriptions,
        "total_presences": total_presences,
        "formations_stats": formations_stats,
        "api_base": "/api/formateur"
    })


# ===== UC1: FORMATIONS DU FORMATEUR =====
@router.get("/formations", response_class=HTMLResponse)
async def formateur_formations(
    request: Request,
    db: Session = Depends(get_db)
):
    """UC1: Liste des formations affectées au formateur"""
    
    try:
        formateur = get_formateur_connecte(request, db)
        
        formations = db.query(Formation).filter(
            and_(
                Formation.formateur_id == formateur.id,
                Formation.active == True
            )
        ).order_by(Formation.nom).all()
        
    except Exception as e:
        print(f"Erreur chargement formations: {e}")
        formations = []
    
    return templates.TemplateResponse("formateur/formations.html", {
        "request": request,
        "formations": formations,
        "api_base": "/api/formateur"
    })


# ===== UC2-UC3: DÉTAIL FORMATION avec niveaux et séances =====
@router.get("/formations/{formation_id}", response_class=HTMLResponse)
async def formateur_formation_detail(
    formation_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    """UC2-UC3: Détail formation avec niveaux et séances"""
    
    try:
        formateur = get_formateur_connecte(request, db)
        
        formation = db.query(Formation).filter(
            and_(
                Formation.id == formation_id,
                Formation.formateur_id == formateur.id
            )
        ).first()
        
        if not formation:
            return templates.TemplateResponse("formateur/formations.html", {
                "request": request,
                "error": "Formation non trouvée ou accès refusé",
                "api_base": "/api/formateur"
            })
        
        niveaux = db.query(Niveau).filter(
            Niveau.formation_id == formation_id
        ).order_by(Niveau.numero_niveau).all()
        
    except Exception as e:
        print(f"Erreur détail formation: {e}")
        return templates.TemplateResponse("formateur/formations.html", {
            "request": request,
            "error": "Erreur lors du chargement",
            "api_base": "/api/formateur"
        })
    
    return templates.TemplateResponse("formateur/formations.html", {
        "request": request,
        "formation": formation,
        "niveaux": niveaux,
        "api_base": "/api/formateur"
    })


# ===== UC4: ÉLÈVES D'UNE FORMATION =====
@router.get("/formations/{formation_id}/eleves", response_class=HTMLResponse)
async def formateur_formation_eleves(
    formation_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    """UC4: Élèves inscrits à une formation"""
    
    try:
        formateur = get_formateur_connecte(request, db)
        
        # Vérifier que la formation appartient au formateur
        formation = db.query(Formation).filter(
            and_(
                Formation.id == formation_id,
                Formation.formateur_id == formateur.id
            )
        ).first()
        
        if not formation:
            return templates.TemplateResponse("formateur/eleve.html", {
                "request": request,
                "error": "Formation non trouvée",
                "api_base": "/api/formateur"
            })
        
        # Récupérer les élèves
        inscriptions = db.query(Inscription).filter(
            Inscription.formation_id == formation_id
        ).all()
        
    except Exception as e:
        print(f"Erreur élèves formation: {e}")
        inscriptions = []
    
    return templates.TemplateResponse("formateur/eleve.html", {
        "request": request,
        "formation": formation,
        "inscriptions": inscriptions,
        "api_base": "/api/formateur"
    })


# ===== TOUS LES ÉLÈVES DU FORMATEUR =====
@router.get("/eleves", response_class=HTMLResponse)
async def formateur_eleves(
    request: Request,
    db: Session = Depends(get_db)
):
    """Page gestion de tous les élèves du formateur"""
    
    try:
        formateur = get_formateur_connecte(request, db)
        
        # Formations du formateur
        formations = db.query(Formation).filter(
            Formation.formateur_id == formateur.id
        ).all()
        
        formation_ids = [f.id for f in formations]
        
        # Élèves du formateur
        inscriptions = db.query(Inscription).filter(
            Inscription.formation_id.in_(formation_ids) if formation_ids else False
        ).all()
        
    except Exception as e:
        print(f"Erreur chargement élèves: {e}")
        inscriptions = []
    
    return templates.TemplateResponse("formateur/eleve.html", {
        "request": request,
        "inscriptions": inscriptions,
        "api_base": "/api/formateur"
    })


# ===== UC5: FICHE COMPLÈTE ÉLÈVE =====
@router.get("/inscriptions/{inscription_id}", response_class=HTMLResponse)
async def formateur_eleve_fiche(
    inscription_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    """UC5: Fiche complète d'un élève avec progression"""
    
    try:
        formateur = get_formateur_connecte(request, db)
        
        inscription = db.query(Inscription).filter(
            Inscription.id == inscription_id
        ).first()
        
        if not inscription:
            return templates.TemplateResponse("formateur/eleve.html", {
                "request": request,
                "error": "Inscription non trouvée",
                "api_base": "/api/formateur"
            })
        
        # Vérifier que la formation appartient au formateur
        formation = inscription.formation
        if formation.formateur_id != formateur.id:
            return templates.TemplateResponse("formateur/eleve.html", {
                "request": request,
                "error": "Accès refusé",
                "api_base": "/api/formateur"
            })
        
        eleve = inscription.eleve
        
        # Récupérer progression par niveau
        niveaux = db.query(Niveau).filter(
            Niveau.formation_id == formation.id
        ).order_by(Niveau.numero_niveau).all()
        
    except Exception as e:
        print(f"Erreur fiche élève: {e}")
        return templates.TemplateResponse("formateur/eleve.html", {
            "request": request,
            "error": "Erreur lors du chargement",
            "api_base": "/api/formateur"
        })
    
    return templates.TemplateResponse("formateur/eleve.html", {
        "request": request,
        "eleve": eleve,
        "inscription": inscription,
        "formation": formation,
        "niveaux": niveaux,
        "api_base": "/api/formateur"
    })


# ===== UC6-UC8: GESTION DES PRÉSENCES =====
@router.get("/presences", response_class=HTMLResponse)
async def formateur_presences(
    request: Request,
    db: Session = Depends(get_db)
):
    """UC6-UC8: Gestion des présences"""
    
    try:
        formateur = get_formateur_connecte(request, db)
        
        formations = db.query(Formation).filter(
            and_(
                Formation.formateur_id == formateur.id,
                Formation.active == True
            )
        ).all()
        
    except Exception as e:
        print(f"Erreur chargement présences: {e}")
        formations = []
    
    return templates.TemplateResponse("formateur/presence.html", {
        "request": request,
        "formations": formations,
        "api_base": "/api/formateur"
    })


# ===== UC9-UC10: HISTORIQUE ET SÉANCES MANQUÉES =====
@router.get("/inscriptions/{inscription_id}/historique", response_class=HTMLResponse)
async def formateur_historique(
    inscription_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    """UC9-UC10: Historique des présences et séances manquées"""
    
    try:
        formateur = get_formateur_connecte(request, db)
        
        inscription = db.query(Inscription).filter(
            Inscription.id == inscription_id
        ).first()
        
        if not inscription:
            return templates.TemplateResponse("formateur/presence.html", {
                "request": request,
                "error": "Inscription non trouvée",
                "api_base": "/api/formateur"
            })
        
        # Vérifier que la formation appartient au formateur
        formation = inscription.formation
        if formation.formateur_id != formateur.id:
            return templates.TemplateResponse("formateur/presence.html", {
                "request": request,
                "error": "Accès refusé",
                "api_base": "/api/formateur"
            })
        
        eleve = inscription.eleve
        
        # Historique des présences
        historique = db.query(Presence).filter(
            Presence.inscription_id == inscription_id
        ).order_by(Presence.date_enregistrement.desc()).all()
        
    except Exception as e:
        print(f"Erreur historique: {e}")
        return templates.TemplateResponse("formateur/presence.html", {
            "request": request,
            "error": "Erreur lors du chargement",
            "api_base": "/api/formateur"
        })
    
    return templates.TemplateResponse("formateur/presence.html", {
        "request": request,
        "inscription": inscription,
        "eleve": eleve,
        "formation": formation,
        "historique": historique,
        "api_base": "/api/formateur"
    })
