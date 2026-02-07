"""
Formateur (Trainer) router module
"""
from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
# from app.core.security import get_current_user # Temporarily disabled for viewing

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/dashboard")
async def get_dashboard(request: Request, db: Session = Depends(get_db)):
    """Get formateur dashboard page"""
    return templates.TemplateResponse("formateur/dashboard.html", {"request": request})

@router.get("/formations")
async def get_formations(request: Request, db: Session = Depends(get_db)):
    """Get formateur formations page"""
    return templates.TemplateResponse("formateur/formations.html", {"request": request})

@router.get("/presence")
async def get_presence(request: Request, db: Session = Depends(get_db)):
    """Get presence page"""
    return templates.TemplateResponse("formateur/presence.html", {"request": request})

@router.get("/eleves")
async def get_eleves(request: Request, db: Session = Depends(get_db)):
    """Get eleves page"""
    return templates.TemplateResponse("formateur/eleve.html", {"request": request})
