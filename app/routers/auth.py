"""
Routes d'authentification et navigation
Landing -> Login -> Dashboard (selon le rôle)
"""
from fastapi import APIRouter, Request, Form, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py

from app.database import get_db
from app.models.user import User
from app.models.formateur import Formateur
=======
import hashlib

from app.database import get_db
from app.models.user import User
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py

router = APIRouter(tags=["auth"])

# Template configuration
templates = Jinja2Templates(directory="app/templates")

# Configuration des sessions
SESSION_COOKIE_NAME = "session_token"
SESSION_EXPIRE_DAYS = 7

# Mapping des rôles vers leurs dashboards
ROLE_DASHBOARD_MAP = {
    "admin": "/admin/dashboard",
    "formateur": "/formateur/dashboard",
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py
    "responsable": "/responsable/dashboard",
    "chef": "/chef/dashboard",
    "chef_formation": "/chef/dashboard"
=======
    "chef_formation": "/responsable/dashboard"  # chef_formation va vers responsable/dashboard
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
}


def create_session_token(user_id: int, username: str, role: str) -> str:
    """Créer un token de session simple (format: user_id:username:role:timestamp)"""
    timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    return f"{user_id}:{username}:{role}:{timestamp}"


def parse_session_token(token: str) -> dict:
    """Parser le token de session"""
    try:
        parts = token.split(":")
        if len(parts) >= 4:
            return {
                "user_id": int(parts[0]),
                "username": parts[1],
                "role": parts[2],
                "timestamp": parts[3]
            }
    except:
        pass
    return None


def get_current_user_from_cookie(request: Request) -> dict:
    """Récupérer l'utilisateur actuel depuis le cookie de session"""
    session_token = request.cookies.get(SESSION_COOKIE_NAME)
    if not session_token:
        return None
    return parse_session_token(session_token)


@router.get("/", response_class=HTMLResponse)
async def landing(request: Request):
    """Page d'accueil - Landing"""
    return templates.TemplateResponse("landing/landing.html", {"request": request})


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request, error: str = None):
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py
    """Page de connexion"""
    # Si déjà connecté, rediriger vers le dashboard approprié
    user = get_current_user_from_cookie(request)
    if user:
        dashboard = ROLE_DASHBOARD_MAP.get(user["role"], "/formateur/dashboard")
        return RedirectResponse(url=dashboard, status_code=303)
    
=======
    """Page de connexion - Toujours afficher le formulaire"""
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
    return templates.TemplateResponse("auth/login.html", {"request": request, "error": error})


@router.post("/login")
async def login_post(
    request: Request,
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py
    email: str = Form(...),
=======
    username: str = Form(...),  # C'est l'email dans la table
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    """
    Authentification réelle avec vérification dans la base de données
    Redirection vers le dashboard selon le rôle
    """
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py
    try:
        # Rechercher l'utilisateur par email
        user = db.query(User).filter(User.email == email).first()
        
        # Vérifier si l'utilisateur existe
        if not user:
=======
    print(f"[DEBUG] Login attempt - username: {username}")
    try:
        # Rechercher l'utilisateur par email (username = email dans notre cas)
        print(f"[DEBUG] Querying database for user: {username}")
        user = db.query(User).filter(User.email == username).first()
        print(f"[DEBUG] User found: {user is not None}")
        
        # Vérifier si l'utilisateur existe
        if not user:
            print(f"[DEBUG] User not found: {username}")
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
            return templates.TemplateResponse("auth/login.html", {
                "request": request,
                "error": "Email ou mot de passe incorrect"
            }, status_code=401)
        
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py
        # Vérifier le mot de passe (sans cryptage pour l'instant)
        if user.mot_de_passe != password:
=======
        print(f"[DEBUG] User ID: {user.id}, Role: {user.role}, Actif: {user.actif}")
        
        # Vérifier le mot de passe (comparaison directe sans cryptage)
        print(f"[DEBUG] Checking password - Input: '{password}' | DB: '{user.mot_de_passe}'")
        if user.mot_de_passe != password:
            print(f"[DEBUG] Password mismatch!")
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
            return templates.TemplateResponse("auth/login.html", {
                "request": request,
                "error": "Email ou mot de passe incorrect"
            }, status_code=401)
        
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py
        # Vérifier si le compte est actif
        if not user.actif:
=======
        print(f"[DEBUG] Password match! Proceeding with login...")
        
        # Vérifier si le compte est actif
        if not user.actif:
            print(f"[DEBUG] Account disabled for user: {username}")
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
            return templates.TemplateResponse("auth/login.html", {
                "request": request,
                "error": "Ce compte est désactivé. Contactez l'administrateur."
            }, status_code=403)
        
        # Créer le token de session
        session_token = create_session_token(user.id, user.email, user.role)
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py
        
        # Déterminer le dashboard selon le rôle
        dashboard_url = ROLE_DASHBOARD_MAP.get(user.role, "/formateur/dashboard")
        
        # Créer la réponse avec redirection
        response = RedirectResponse(url=dashboard_url, status_code=303)
=======
        print(f"[DEBUG] Session token created: {session_token[:20]}...")
        
        # Déterminer le dashboard selon le rôle
        dashboard_url = ROLE_DASHBOARD_MAP.get(user.role, "/formateur/dashboard")
        print(f"[DEBUG] Redirecting to: {dashboard_url}")
        
        # Créer la réponse avec redirection
        response = RedirectResponse(url=dashboard_url, status_code=302)
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
        
        # Définir le cookie de session
        expires = datetime.utcnow() + timedelta(days=SESSION_EXPIRE_DAYS)
        response.set_cookie(
            key=SESSION_COOKIE_NAME,
            value=session_token,
            httponly=True,
            secure=False,
            samesite="lax",
            expires=expires.strftime("%a, %d %b %Y %H:%M:%S GMT")
        )
        
        print(f"[AUTH] Utilisateur connecté: {user.email} (rôle: {user.role}) -> {dashboard_url}")
        
        return response
        
    except Exception as e:
        print(f"[AUTH ERROR] Login failed: {e}")
        import traceback
        traceback.print_exc()
        return templates.TemplateResponse("auth/login.html", {
            "request": request,
            "error": f"Erreur serveur: {str(e)}"
        }, status_code=500)


@router.get("/logout")
async def logout():
    """Déconnexion"""
    response = RedirectResponse(url="/login", status_code=303)
    # Supprimer le cookie de session
    response.delete_cookie(key=SESSION_COOKIE_NAME)
    print("[AUTH] Utilisateur déconnecté")
    return response


@router.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request, error: str = None):
    """Page d'inscription"""
    return templates.TemplateResponse("auth/signup.html", {"request": request, "error": error})


@router.post("/signup")
async def signup_post(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    nom: str = Form(...),
    prenom: str = Form(...),
    role: str = Form(default="formateur"),
    db: Session = Depends(get_db)
):
    """Inscription d'un nouvel utilisateur"""
    try:
        # Validation
        if not nom or len(nom) < 2:
            return templates.TemplateResponse("auth/signup.html", {
                "request": request,
                "error": "Le nom doit contenir au moins 2 caractères"
            })
        
        if not prenom or len(prenom) < 2:
            return templates.TemplateResponse("auth/signup.html", {
                "request": request,
                "error": "Le prénom doit contenir au moins 2 caractères"
            })
        
        if not password or len(password) < 6:
            return templates.TemplateResponse("auth/signup.html", {
                "request": request,
                "error": "Le mot de passe doit contenir au moins 6 caractères"
            })
        
        if not email or "@" not in email:
            return templates.TemplateResponse("auth/signup.html", {
                "request": request,
                "error": "Veuillez entrer une adresse email valide"
            })
        
        # Vérifier si existe déjà
        existing_email = db.query(User).filter(User.email == email).first()
        if existing_email:
            return templates.TemplateResponse("auth/signup.html", {
                "request": request,
                "error": "Cette adresse email est déjà utilisée"
            })
        
        # Valider rôle (doit correspondre à l'enum dans la base)
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py
        valid_roles = ["admin", "formateur", "chef_formation", "responsable"]
=======
        valid_roles = ["admin", "formateur", "chef_formation"]
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
        if role not in valid_roles:
            role = "formateur"
        
        # Créer utilisateur avec les champs corrects de la table
        new_user = User(
            nom=nom,
            prenom=prenom,
            email=email,
            mot_de_passe=password,  # Stocké en clair pour l'instant
            role=role,
            actif=True,
            date_inscription=datetime.utcnow()
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        print(f"[AUTH] Nouvel utilisateur créé: {email} (rôle: {role})")
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py

        # Si c'est un formateur, créer aussi le profil Formateur linked by email
        if role == "formateur":
            try:
                # Vérifier si existe déjà (par email)
                existing_formateur = db.query(Formateur).filter(Formateur.email == email).first()
                if not existing_formateur:
                    new_formateur = Formateur(
                        nom=nom,
                        prenom=prenom,
                        email=email,
                        date_embauche=datetime.now().date(),
                        actif=True
                    )
                    db.add(new_formateur)
                    db.commit()
                    print(f"[AUTH] Profil Formateur créé pour {email}")
            except Exception as e:
                print(f"[AUTH ERROR] Failed to create Formateur profile: {e}")
                # On ne bloque pas l'inscription, mais on loggue l'erreur
=======
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
        
        # Connexion automatique après inscription
        session_token = create_session_token(new_user.id, new_user.email, new_user.role)
        dashboard_url = ROLE_DASHBOARD_MAP.get(new_user.role, "/formateur/dashboard")
        
        response = RedirectResponse(url=dashboard_url, status_code=303)
        expires = datetime.utcnow() + timedelta(days=SESSION_EXPIRE_DAYS)
        response.set_cookie(
            key=SESSION_COOKIE_NAME,
            value=session_token,
            httponly=True,
            secure=False,
            samesite="lax",
            expires=expires.strftime("%a, %d %b %Y %H:%M:%S GMT")
        )
        
        return response
        
    except Exception as e:
        print(f"[AUTH ERROR] Signup failed: {e}")
        import traceback
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py
        tb = traceback.format_exc()
        from fastapi.responses import PlainTextResponse
        return PlainTextResponse(content=f"Signup Error: {e}\n\n{tb}", status_code=500)
=======
        traceback.print_exc()
        return templates.TemplateResponse("auth/signup.html", {
            "request": request,
            "error": f"Erreur lors de l'inscription: {str(e)}"
        }, status_code=500)
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py


@router.get("/init-admin")
async def init_admin_user(db: Session = Depends(get_db)):
    """Créer un utilisateur admin par défaut si aucun n'existe"""
    try:
        # Vérifier si un admin existe
        admin_exists = db.query(User).filter(User.role == "admin").first()
        if admin_exists:
            return {"status": "Admin already exists", "email": admin_exists.email}
        
        # Créer admin par défaut
        admin = User(
            nom="Admin",
            prenom="System",
            email="admin@astba.tn",
            mot_de_passe="admin123",
            role="admin",
            actif=True,
            date_inscription=datetime.utcnow()
        )
        db.add(admin)
        db.commit()
        
        return {
            "status": "Admin created successfully",
            "email": "admin@astba.tn",
            "password": "admin123"
        }
    except Exception as e:
        return {"status": "Error", "message": str(e)}


@router.get("/check-db")
async def check_database(db: Session = Depends(get_db)):
    """Vérifier la connexion à la base de données"""
    try:
        users_count = db.query(User).count()
        users = db.query(User).all()
        user_list = [{"id": u.id, "email": u.email, "role": u.role, "actif": u.actif} for u in users]
        return {
            "status": "OK",
            "users_count": users_count,
            "users": user_list
        }
    except Exception as e:
        return {"status": "Error", "message": str(e)}

<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/routers/auth.py

=======
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/routers/auth.py
@router.get("/api/auth/me")
async def get_current_user_api(request: Request):
    """API pour récupérer les informations de l'utilisateur connecté"""
    user = get_current_user_from_cookie(request)
    if not user:
        raise HTTPException(status_code=401, detail="Non authentifié")
    return {
        "user_id": user["user_id"],
        "username": user["username"],
        "role": user["role"]
    }


@router.get("/api/auth/check")
async def check_auth(request: Request, required_role: str = None):
    """Vérifier si l'utilisateur est authentifié et a le rôle requis"""
    user = get_current_user_from_cookie(request)
    
    if not user:
        return {"authenticated": False, "error": "Non authentifié"}
    
    if required_role and user["role"] != required_role:
        return {
            "authenticated": True,
            "role": user["role"],
            "authorized": False,
            "error": f"Rôle requis: {required_role}"
        }
    
    return {
        "authenticated": True,
        "role": user["role"],
        "authorized": True,
        "user": user
    }
