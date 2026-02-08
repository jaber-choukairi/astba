"""
ASTBA - Application de Suivi de Trainings et d'Apprenants
Backend FastAPI - Main Application
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime

from app.database import Base, engine, test_connection, init_db
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/main.py
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/main.py
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/main.py
<<<<<<< C:/Users/habbo/OneDrive/Bureau/astab/app/main.py
from app.routers import formateur, formateur_pages, auth, admin, responsable
=======
from app.routers import formateur, formateur_pages, auth, admin
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/main.py
=======
from app.routers import formateur, formateur_pages, auth, admin
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/main.py
=======
from app.routers import formateur, formateur_pages, auth, admin
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/main.py
=======
from app.routers import formateur, formateur_pages, auth, admin
>>>>>>> C:/Users/habbo/.windsurf/worktrees/astab/astab-08db74dd/app/main.py

# ===== INIT APP =====
app = FastAPI(
    title="ASTBA Backend",
    description="Application de Suivi de Trainings et d'Apprenants",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ===== CORS =====
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== DATABASE =====
print("Initialisation ASTBA Backend...")
if test_connection():
    print("[OK] Connection to MySQL successful!")
    # Créer les tables si elles n'existent pas
    try:
        init_db()
        print("[OK] Database tables created/verified!")
    except Exception as e:
        print(f"[WARNING] Database init error: {e}")
else:
    print("ERROR: Cannot connect to database!")

# ===== STATIC FILES =====
try:
    app.mount("/static", StaticFiles(directory="app/static"), name="static")
except Exception as e:
    print(f"Warning: Static files not mounted: {e}")

# ===== TEMPLATES =====
try:
    templates = Jinja2Templates(directory="app/templates")
except Exception as e:
    print(f"Warning: Templates not loaded: {e}")

# ===== ROUTERS =====
print("[*] Including auth router...")
app.include_router(auth.router)              # Landing, Login
print("[*] Including admin router...")
app.include_router(admin.router)             # Admin dashboard & CRUD
print("[*] Including formateur router...")
app.include_router(formateur.router)         # API REST endpoints
print("[*] Including formateur_pages router...")
app.include_router(formateur_pages.router)   # HTML pages
print("[*] Including admin router...")
app.include_router(admin.router, prefix="/admin", tags=["admin"])
print("[*] Including responsable router...")
app.include_router(responsable.router, prefix="/responsable", tags=["responsable"])
print("[*] Including chef router (aliased to responsable)...")
app.include_router(responsable.router, prefix="/chef", tags=["chef"])
print("[OK] All routers included successfully!")

# ===== HEALTH CHECK =====
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "operational",
        "service": "ASTBA Backend",
        "timestamp": datetime.now(),
        "version": "2.0.0"
    }

# ===== ROOT =====
# Note: La route "/" est geree par auth.router (landing page)
