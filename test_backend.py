"""
Test du backend ASTBA
Vérifie tous les imports et la connexion MySQL
"""
import sys
sys.path.insert(0, r'c:\Users\habbo\OneDrive\Bureau\astab')

from app.database import test_connection
from app.models import Eleve, Formation, Niveau, Seance, Inscription, Presence, Certificat
from app.routers import formateur
from app.schemas import (
    EleveResponse,
    FormationResponse,
    NiveauResponse,
    SeanceResponse,
    PresenceResponse,
)

print("\n" + "="*70)
print("ASTBA BACKEND TEST".center(70))
print("="*70)

# Test 1: Models
print("\n[1] Testing SQLAlchemy Models...")
models = [Eleve, Formation, Niveau, Seance, Inscription, Presence, Certificat]
for model in models:
    print(f"    OK {model.__tablename__}")

# Test 2: Schemas
print("\n[2] Testing Pydantic Schemas...")
schemas = [EleveResponse, FormationResponse, NiveauResponse, SeanceResponse, PresenceResponse]
for schema in schemas:
    print(f"    OK {schema.__name__}")

# Test 3: Routers
print("\n[3] Testing FastAPI Routers...")
print(f"    OK formateur router with {len(formateur.router.routes)} routes")

# Test 4: Database Connection
print("\n[4] Testing MySQL Connection...")
connected = test_connection()

print("\n" + "="*70)
if connected:
    print("SUCCESS: Backend is ready!".center(70))
else:
    print("WARNING: Database connection failed".center(70))
print("="*70 + "\n")
