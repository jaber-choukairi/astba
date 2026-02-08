
import sys
import os

# Ajoutez le répertoire parent au chemin pour importer l'application
sys.path.append(os.getcwd())

from app.database import SessionLocal
from app.models import Eleve

try:
    db = SessionLocal()
    print("Checking database connection... OK")
    
    eleves = db.query(Eleve).all()
    print(f"Total students found: {len(eleves)}")
    
    active_eleves = db.query(Eleve).filter(Eleve.actif == True).all()
    print(f"Active students found: {len(active_eleves)}")
    
    for e in eleves:
        print(f"ID: {e.id}, Nom: {e.nom}, Prenom: {e.prenom}, Actif: {e.actif}")
        
except Exception as e:
    print(f"Error: {e}")
finally:
    db.close()
