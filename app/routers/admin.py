"""
Admin router module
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
    """Get admin dashboard page"""
    return templates.TemplateResponse("admin/dashboard.html", {"request": request})

@router.get("/eleves")
async def get_eleves(request: Request, db: Session = Depends(get_db)):
    """Get all eleves page"""
    return templates.TemplateResponse("admin/eleves.html", {"request": request})

@router.get("/certificats")
async def get_certificats(request: Request, db: Session = Depends(get_db)):
    """Get certificates page"""
    return templates.TemplateResponse("admin/certificats.html", {"request": request})

@router.get("/historique")
async def get_historique(request: Request, db: Session = Depends(get_db)):
    """Get historique page"""
    return templates.TemplateResponse("admin/historique.html", {"request": request})
