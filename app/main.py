from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse

from app.database import Base, engine
from app.routers import auth, formateur, responsable, admin

# ===============================
# Initialisation de l'application
# ===============================
app = FastAPI(
    title="ASTBA – Training & Attendance Tracking",
    description="Plateforme de gestion des formations, présences et certifications de l'association ASTBA",
    version="1.0.0"
)

# ===============================
# Base de données
# ===============================
# Création des tables (DEV / Hackathon uniquement)
Base.metadata.create_all(bind=engine)

# ===============================
# Static files (CSS / JS)
# ===============================
app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)

# ===============================
# Templates Jinja2
# ===============================
templates = Jinja2Templates(directory="app/templates")

# ===============================
# Routers (par rôle)
# ===============================
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(formateur.router, prefix="/formateur", tags=["Formateur"])
app.include_router(responsable.router, prefix="/responsable", tags=["Responsable"])
app.include_router(admin.router, prefix="/admin", tags=["Admin"])

# ===============================
# Route racine (Landing Page)
# ===============================
@app.get("/")
def root(request: Request):
    return templates.TemplateResponse("landing/landing.html", {"request": request})
