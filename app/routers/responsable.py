"""
Responsable (Supervisor) router module
"""
from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
# from app.core.security import get_current_user # Temporarily disabled for demo/viewing

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/dashboard")
async def get_dashboard(request: Request, db: Session = Depends(get_db)):
    """Get responsable dashboard page"""
    return templates.TemplateResponse("responsable/dashboard.html", {"request": request})

@router.get("/formations")
async def get_formations(request: Request, db: Session = Depends(get_db)):
    """Get formations page"""
    # TODO: Pass actual formations data
    return templates.TemplateResponse("responsable/formations.html", {"request": request})

@router.get("/affectations")
async def get_affectations(request: Request, db: Session = Depends(get_db)):
    """Get affectations (assignments) page"""
    return templates.TemplateResponse("responsable/affectations.html", {"request": request})

@router.get("/suivi")
async def get_suivi(request: Request, db: Session = Depends(get_db)):
    """Get suivi (tracking) page"""
    return templates.TemplateResponse("responsable/suivi.html", {"request": request})
