"""
Test Script - Verifier que le backend fonctionne correctement
"""
import sys
sys.path.insert(0, '/c/Users/habbo/OneDrive/Bureau/astab')

from app.database import test_connection, SessionLocal
from app.models import Formation, Niveau, Seance, Eleve, Inscription, Presence

print("=" * 60)
print("TEST BACKEND ASTBA - CONNEXION ET MODELS")
print("=" * 60)

# Test 1: Connection
print("\n[TEST 1] Connection a MySQL...")
if test_connection():
    print("✓ Connection OK")
else:
    print("✗ Connection FAILED")
    sys.exit(1)

# Test 2: Query Tables
print("\n[TEST 2] Lecture des tables...")
try:
    db = SessionLocal()
    
    formations = db.query(Formation).all()
    print(f"✓ Formations: {len(formations)} trouvees")
    
    niveaux = db.query(Niveau).all()
    print(f"✓ Niveaux: {len(niveaux)} trouves")
    
    seances = db.query(Seance).all()
    print(f"✓ Seances: {len(seances)} trouvees")
    
    eleves = db.query(Eleve).all()
    print(f"✓ Eleves: {len(eleves)} trouves")
    
    inscriptions = db.query(Inscription).all()
    print(f"✓ Inscriptions: {len(inscriptions)} trouvees")
    
    presences = db.query(Presence).all()
    print(f"✓ Presences: {len(presences)} enregistrees")
    
    db.close()
    
except Exception as e:
    print(f"✗ Error: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("ALL TESTS PASSED - Backend is ready!")
print("=" * 60)
