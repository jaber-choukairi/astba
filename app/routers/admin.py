"""
Admin Router - Gestion complète de l'interface admin
CRUD pour formateurs, élèves, formations, niveaux, séances, inscriptions, présences
"""
from fastapi import APIRouter, Request, Form, Depends, HTTPException, Query
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import Optional
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/admin.py
from datetime import datetime, date, timedelta
=======
from datetime import datetime, date
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/admin.py

from app.database import get_db
from app.models.user import User
from app.models.formateur import Formateur
from app.models.eleve import Eleve
from app.models.formation import Formation
from app.models.niveau import Niveau
from app.models.seance import Seance
from app.models.inscription import Inscription
from app.models.presence import Presence
from app.models.certificat import Certificat

router = APIRouter(prefix="/admin", tags=["admin"])
templates = Jinja2Templates(directory="app/templates")

# ============================================
# HELPER FUNCTIONS
# ============================================

async def require_admin(request: Request):
    """Vérifie que l'utilisateur est admin"""
    session_token = request.cookies.get("session_token")
    if not session_token:
        raise HTTPException(status_code=401, detail="Non authentifié")
    
    parts = session_token.split(":")
    if len(parts) < 3:
        raise HTTPException(status_code=401, detail="Session invalide")
    
    role = parts[2]
    if role != "admin":
        raise HTTPException(status_code=403, detail="Accès réservé aux administrateurs")
    
    return True

# ============================================
# DASHBOARD
# ============================================

@router.get("/dashboard", response_class=HTMLResponse)
async def admin_dashboard(request: Request, db: Session = Depends(get_db)):
    """Page d'accueil du dashboard admin"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/admin.py
    today = date.today()
    start_of_day = datetime(today.year, today.month, today.day)
    
=======
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/admin.py
    stats = {
        "formateurs": db.query(Formateur).filter(Formateur.actif == True).count(),
        "eleves": db.query(Eleve).filter(Eleve.actif == True).count(),
        "formations": db.query(Formation).filter(Formation.active == True).count(),
        "inscriptions": db.query(Inscription).count(),
        "presences_aujourdhui": db.query(Presence).filter(
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/admin.py
            Presence.date_enregistrement >= start_of_day
=======
            func.date(Presence.date_enregistrement) == date.today()
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/admin.py
        ).count(),
        "certificats": db.query(Certificat).count()
    }
    
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/admin.py
    recent_inscriptions = db.query(Inscription).join(Eleve).join(Formation).order_by(desc(Inscription.date_inscription)).limit(5).all()
=======
    recent_inscriptions = db.query(Inscription).order_by(desc(Inscription.date_inscription)).limit(5).all()
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/admin.py
    
    return templates.TemplateResponse("admin/dashboard.html", {
        "request": request,
        "stats": stats,
        "recent_inscriptions": recent_inscriptions,
        "page": "dashboard"
    })

# ============================================
# FORMATEURS CRUD
# ============================================

@router.get("/formateurs", response_class=HTMLResponse)
async def list_formateurs(
    request: Request, 
    db: Session = Depends(get_db),
    search: Optional[str] = Query(None)
):
    """Liste des formateurs"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    query = db.query(Formateur)
    
    if search:
        query = query.filter(
            (Formateur.nom.ilike(f"%{search}%")) |
            (Formateur.prenom.ilike(f"%{search}%")) |
            (Formateur.email.ilike(f"%{search}%"))
        )
    
    formateurs = query.order_by(Formateur.nom).all()
    
    return templates.TemplateResponse("admin/formateurs/list.html", {
        "request": request,
        "formateurs": formateurs,
        "search": search,
        "page": "formateurs"
    })

@router.get("/formateurs/create", response_class=HTMLResponse)
async def create_formateur_form(request: Request, db: Session = Depends(get_db)):
    """Formulaire de création de formateur"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    return templates.TemplateResponse("admin/formateurs/form.html", {
        "request": request,
        "formateur": None,
        "page": "formateurs",
        "action": "create"
    })

@router.post("/formateurs/create")
async def create_formateur(
    request: Request,
    nom: str = Form(...),
    prenom: str = Form(...),
    email: str = Form(...),
    telephone: Optional[str] = Form(None),
    specialite: Optional[str] = Form(None),
    date_embauche: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """Créer un formateur"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    formateur = Formateur(
        nom=nom,
        prenom=prenom,
        email=email,
        telephone=telephone,
        specialite=specialite,
        date_embauche=datetime.strptime(date_embauche, "%Y-%m-%d").date() if date_embauche else date.today(),
        actif=True
    )
    
    db.add(formateur)
    db.commit()
    
    return RedirectResponse(url="/admin/formateurs", status_code=303)

@router.get("/formateurs/{formateur_id}/edit", response_class=HTMLResponse)
async def edit_formateur_form(request: Request, formateur_id: int, db: Session = Depends(get_db)):
    """Formulaire d'édition de formateur"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    formateur = db.query(Formateur).filter(Formateur.id == formateur_id).first()
    if not formateur:
        raise HTTPException(status_code=404, detail="Formateur non trouvé")
    
    return templates.TemplateResponse("admin/formateurs/form.html", {
        "request": request,
        "formateur": formateur,
        "page": "formateurs",
        "action": "edit"
    })

@router.post("/formateurs/{formateur_id}/edit")
async def update_formateur(
    request: Request,
    formateur_id: int,
    nom: str = Form(...),
    prenom: str = Form(...),
    email: str = Form(...),
    telephone: Optional[str] = Form(None),
    specialite: Optional[str] = Form(None),
    actif: bool = Form(False),
    db: Session = Depends(get_db)
):
    """Mettre à jour un formateur"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    formateur = db.query(Formateur).filter(Formateur.id == formateur_id).first()
    if not formateur:
        raise HTTPException(status_code=404, detail="Formateur non trouvé")
    
    formateur.nom = nom
    formateur.prenom = prenom
    formateur.email = email
    formateur.telephone = telephone
    formateur.specialite = specialite
    formateur.actif = actif
    
    db.commit()
    
    return RedirectResponse(url="/admin/formateurs", status_code=303)

@router.post("/formateurs/{formateur_id}/delete")
async def delete_formateur(request: Request, formateur_id: int, db: Session = Depends(get_db)):
    """Supprimer un formateur"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    formateur = db.query(Formateur).filter(Formateur.id == formateur_id).first()
    if not formateur:
        raise HTTPException(status_code=404, detail="Formateur non trouvé")
    
    formateur.actif = False
    db.commit()
    
    return RedirectResponse(url="/admin/formateurs", status_code=303)

# ============================================
# ÉLÈVES CRUD
# ============================================

@router.get("/eleves", response_class=HTMLResponse)
async def list_eleves(
    request: Request,
    db: Session = Depends(get_db),
    search: Optional[str] = Query(None)
):
    """Liste des élèves"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    query = db.query(Eleve)
    
    if search:
        query = query.filter(
            (Eleve.nom.ilike(f"%{search}%")) |
            (Eleve.prenom.ilike(f"%{search}%")) |
            (Eleve.email.ilike(f"%{search}%"))
        )
    
    eleves = query.order_by(Eleve.nom).all()
    
    return templates.TemplateResponse("admin/eleves/list.html", {
        "request": request,
        "eleves": eleves,
        "search": search,
        "page": "eleves"
    })

@router.get("/eleves/create", response_class=HTMLResponse)
async def create_eleve_form(request: Request, db: Session = Depends(get_db)):
    """Formulaire de création d'élève"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    return templates.TemplateResponse("admin/eleves/form.html", {
        "request": request,
        "eleve": None,
        "page": "eleves",
        "action": "create"
    })

@router.post("/eleves/create")
async def create_eleve(
    request: Request,
    nom: str = Form(...),
    prenom: str = Form(...),
    email: Optional[str] = Form(None),
    telephone: Optional[str] = Form(None),
    date_naissance: Optional[str] = Form(None),
    adresse: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """Créer un élève"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    eleve = Eleve(
        nom=nom,
        prenom=prenom,
        email=email,
        telephone=telephone,
        date_naissance=datetime.strptime(date_naissance, "%Y-%m-%d").date() if date_naissance else None,
        adresse=adresse,
        actif=True
    )
    
    db.add(eleve)
    db.commit()
    
    return RedirectResponse(url="/admin/eleves", status_code=303)

@router.get("/eleves/{eleve_id}/edit", response_class=HTMLResponse)
async def edit_eleve_form(request: Request, eleve_id: int, db: Session = Depends(get_db)):
    """Formulaire d'édition d'élève"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    eleve = db.query(Eleve).filter(Eleve.id == eleve_id).first()
    if not eleve:
        raise HTTPException(status_code=404, detail="Élève non trouvé")
    
    return templates.TemplateResponse("admin/eleves/form.html", {
        "request": request,
        "eleve": eleve,
        "page": "eleves",
        "action": "edit"
    })

@router.post("/eleves/{eleve_id}/edit")
async def update_eleve(
    request: Request,
    eleve_id: int,
    nom: str = Form(...),
    prenom: str = Form(...),
    email: Optional[str] = Form(None),
    telephone: Optional[str] = Form(None),
    date_naissance: Optional[str] = Form(None),
    adresse: Optional[str] = Form(None),
    actif: bool = Form(False),
    db: Session = Depends(get_db)
):
    """Mettre à jour un élève"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    eleve = db.query(Eleve).filter(Eleve.id == eleve_id).first()
    if not eleve:
        raise HTTPException(status_code=404, detail="Élève non trouvé")
    
    eleve.nom = nom
    eleve.prenom = prenom
    eleve.email = email
    eleve.telephone = telephone
    eleve.adresse = adresse
    eleve.actif = actif
    if date_naissance:
        eleve.date_naissance = datetime.strptime(date_naissance, "%Y-%m-%d").date()
    
    db.commit()
    
    return RedirectResponse(url="/admin/eleves", status_code=303)

@router.post("/eleves/{eleve_id}/delete")
async def delete_eleve(request: Request, eleve_id: int, db: Session = Depends(get_db)):
    """Supprimer un élève"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    eleve = db.query(Eleve).filter(Eleve.id == eleve_id).first()
    if not eleve:
        raise HTTPException(status_code=404, detail="Élève non trouvé")
    
    eleve.actif = False
    db.commit()
    
    return RedirectResponse(url="/admin/eleves", status_code=303)

# ============================================
# FORMATIONS CRUD
# ============================================

@router.get("/formations", response_class=HTMLResponse)
async def list_formations(request: Request, db: Session = Depends(get_db)):
    """Liste des formations"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    formations = db.query(Formation).order_by(Formation.nom).all()
    formateurs = db.query(Formateur).filter(Formateur.actif == True).all()
    
    return templates.TemplateResponse("admin/formations/list.html", {
        "request": request,
        "formations": formations,
        "formateurs": formateurs,
        "page": "formations"
    })

@router.post("/formations/create")
async def create_formation(
    request: Request,
    nom: str = Form(...),
    description: Optional[str] = Form(None),
    formateur_id: Optional[int] = Form(None),
    db: Session = Depends(get_db)
):
    """Créer une formation"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    formation = Formation(
        nom=nom,
        description=description,
        formateur_id=formateur_id,
        active=True
    )
    
    db.add(formation)
    db.commit()
    db.refresh(formation)
    
    # Créer automatiquement les 4 niveaux
    for i in range(1, 5):
        niveau = Niveau(
            formation_id=formation.id,
            numero_niveau=i,
            nom=f"Niveau {i}"
        )
        db.add(niveau)
    
    db.commit()
    
    return RedirectResponse(url="/admin/formations", status_code=303)

@router.post("/formations/{formation_id}/edit")
async def update_formation(
    request: Request,
    formation_id: int,
    nom: str = Form(...),
    description: Optional[str] = Form(None),
    formateur_id: Optional[int] = Form(None),
    active: bool = Form(False),
    db: Session = Depends(get_db)
):
    """Mettre à jour une formation"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    formation = db.query(Formation).filter(Formation.id == formation_id).first()
    if not formation:
        raise HTTPException(status_code=404, detail="Formation non trouvée")
    
    formation.nom = nom
    formation.description = description
    formation.formateur_id = formateur_id
    formation.active = active
    
    db.commit()
    
    return RedirectResponse(url="/admin/formations", status_code=303)

@router.post("/formations/{formation_id}/delete")
async def delete_formation(request: Request, formation_id: int, db: Session = Depends(get_db)):
    """Supprimer une formation"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    formation = db.query(Formation).filter(Formation.id == formation_id).first()
    if not formation:
        raise HTTPException(status_code=404, detail="Formation non trouvée")
    
    formation.active = False
    db.commit()
    
    return RedirectResponse(url="/admin/formations", status_code=303)

# ============================================
# INSCRIPTIONS
# ============================================

@router.get("/inscriptions", response_class=HTMLResponse)
async def list_inscriptions(request: Request, db: Session = Depends(get_db)):
    """Liste des inscriptions"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    inscriptions = db.query(Inscription).order_by(desc(Inscription.date_inscription)).all()
    eleves = db.query(Eleve).filter(Eleve.actif == True).all()
    formations = db.query(Formation).filter(Formation.active == True).all()
    
    return templates.TemplateResponse("admin/inscriptions/list.html", {
        "request": request,
        "inscriptions": inscriptions,
        "eleves": eleves,
        "formations": formations,
        "page": "inscriptions"
    })

@router.post("/inscriptions/create")
async def create_inscription(
    request: Request,
    eleve_id: int = Form(...),
    formation_id: int = Form(...),
    db: Session = Depends(get_db)
):
    """Créer une inscription"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    # Vérifier si l'inscription existe déjà
    existing = db.query(Inscription).filter(
        Inscription.eleve_id == eleve_id,
        Inscription.formation_id == formation_id
    ).first()
    
    if existing:
        return RedirectResponse(url="/admin/inscriptions?error=already_exists", status_code=303)
    
    inscription = Inscription(
        eleve_id=eleve_id,
        formation_id=formation_id,
        statut="en_cours"
    )
    
    db.add(inscription)
    db.commit()
    
    return RedirectResponse(url="/admin/inscriptions", status_code=303)

@router.post("/inscriptions/{inscription_id}/statut")
async def update_inscription_statut(
    request: Request,
    inscription_id: int,
    statut: str = Form(...),
    db: Session = Depends(get_db)
):
    """Mettre à jour le statut d'une inscription"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription:
        raise HTTPException(status_code=404, detail="Inscription non trouvée")
    
    inscription.statut = statut
    db.commit()
    
    return RedirectResponse(url="/admin/inscriptions", status_code=303)

# ============================================
# PRÉSENCES (Attendance)
# ============================================

@router.get("/presences", response_class=HTMLResponse)
async def manage_presences(
    request: Request,
    db: Session = Depends(get_db),
    seance_id: Optional[int] = Query(None),
    formation_id: Optional[int] = Query(None)
):
    """Gestion des présences"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    formations = db.query(Formation).filter(Formation.active == True).all()
    seances = []
    inscriptions = []
    selected_seance = None
    
    if formation_id:
        seances = db.query(Seance).join(Niveau).filter(
            Niveau.formation_id == formation_id
        ).order_by(Seance.date_prevue).all()
    
    if seance_id:
        selected_seance = db.query(Seance).filter(Seance.id == seance_id).first()
        if selected_seance:
            niveau = db.query(Niveau).filter(Niveau.id == selected_seance.niveau_id).first()
            if niveau:
                inscriptions = db.query(Inscription).filter(
                    Inscription.formation_id == niveau.formation_id,
                    Inscription.statut == "en_cours"
                ).all()
    
    return templates.TemplateResponse("admin/presences/manage.html", {
        "request": request,
        "formations": formations,
        "seances": seances,
        "inscriptions": inscriptions,
        "selected_seance": selected_seance,
        "formation_id": formation_id,
        "seance_id": seance_id,
        "page": "presences"
    })

@router.post("/presences/enregistrer")
async def enregistrer_presences(
    request: Request,
    seance_id: int = Form(...),
    inscription_ids: list = Form([]),
    presents: list = Form([]),
    db: Session = Depends(get_db)
):
    """Enregistrer les présences pour une séance"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    presents_set = set(int(p) for p in presents) if presents else set()
    
    for inscription_id in inscription_ids:
        inscription_id = int(inscription_id)
        present = inscription_id in presents_set
        
        existing = db.query(Presence).filter(
            Presence.inscription_id == inscription_id,
            Presence.seance_id == seance_id
        ).first()
        
        if existing:
            existing.present = present
            existing.date_enregistrement = datetime.now()
        else:
            presence = Presence(
                inscription_id=inscription_id,
                seance_id=seance_id,
                present=present
            )
            db.add(presence)
    
    db.commit()
    
    return RedirectResponse(url=f"/admin/presences?seance_id={seance_id}", status_code=303)

# ============================================
# CERTIFICATS
# ============================================

@router.get("/certificats", response_class=HTMLResponse)
async def list_certificats(request: Request, db: Session = Depends(get_db)):
    """Liste des certificats générés"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    certificats = db.query(Certificat).order_by(desc(Certificat.date_generation)).all()
    
    return templates.TemplateResponse("admin/certificats/list.html", {
        "request": request,
        "certificats": certificats,
        "page": "certificats"
    })

@router.post("/certificats/generer/{inscription_id}")
async def generer_certificat(
    request: Request,
    inscription_id: int,
    db: Session = Depends(get_db)
):
    """Générer un certificat pour une inscription terminée"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    inscription = db.query(Inscription).filter(Inscription.id == inscription_id).first()
    if not inscription or inscription.statut != "terminee":
        return RedirectResponse(url="/admin/inscriptions?error=not_completed", status_code=303)
    
    existing = db.query(Certificat).filter(Certificat.inscription_id == inscription_id).first()
    if existing:
        return RedirectResponse(url="/admin/certificats", status_code=303)
    
    import random
    numero = f"ASTBA-{datetime.now().year}-{random.randint(1000, 9999)}"
    
    certificat = Certificat(
        inscription_id=inscription_id,
        numero_certificat=numero,
        date_generation=date.today()
    )
    
    db.add(certificat)
    db.commit()
    
    return RedirectResponse(url="/admin/certificats", status_code=303)

# ============================================
# STATISTIQUES ET RAPPORTS
# ============================================

@router.get("/statistiques", response_class=HTMLResponse)
async def statistiques(request: Request, db: Session = Depends(get_db)):
    """Page de statistiques avancées"""
    try:
        await require_admin(request)
    except HTTPException:
        return RedirectResponse(url="/login", status_code=303)
    
    total_eleves = db.query(Eleve).count()
    total_formations = db.query(Formation).count()
    total_formateurs = db.query(Formateur).count()
    
    total_presences = db.query(Presence).count()
    presences_positives = db.query(Presence).filter(Presence.present == True).count()
    taux_presence = (presences_positives / total_presences * 100) if total_presences > 0 else 0
    
    formations_par_formateur = db.query(
        Formateur.nom, Formateur.prenom, func.count(Formation.id)
    ).outerjoin(Formation, Formateur.id == Formation.formateur_id).group_by(Formateur.id).all()
    
    return templates.TemplateResponse("admin/statistiques.html", {
        "request": request,
        "total_eleves": total_eleves,
        "total_formations": total_formations,
        "total_formateurs": total_formateurs,
        "taux_presence": round(taux_presence, 2),
        "formations_par_formateur": formations_par_formateur,
        "page": "statistiques"
    })
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/admin.py
=======

>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/admin.py
