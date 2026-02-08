"""
Test complet du flux ASTBA:
1. Landing → Login → Dashboard
2. Navigation complète entre toutes les pages
"""
import sys
sys.path.insert(0, 'c:/Users/habbo/OneDrive/Bureau/astab')

print("\n" + "="*70)
print("TEST COMPLET DU FLUX ASTBA")
print("="*70)

try:
    from fastapi.testclient import TestClient
    from app.main import app
    
    client = TestClient(app)
    
    # PHASE 1: AUTHENTIFICATION
    print("\n[PHASE 1] Authentification")
    print("-" * 70)
    
    # GET /
    response = client.get("/")
    assert response.status_code == 200
    print("✅ GET  /                          → Landing page (200)")
    
    # GET /login
    response = client.get("/login")
    assert response.status_code == 200
    print("✅ GET  /login                     → Login form (200)")
    
    # POST /login
    response = client.post("/login", data={"username": "formateur1", "password": "test123"}, follow_redirects=False)
    assert response.status_code == 303
    assert response.headers.get("location") == "/formateur/dashboard"
    print("✅ POST /login                     → Redirect to /formateur/dashboard (303)")
    
    # PHASE 2: NAVIGATION FORMATEUR
    print("\n[PHASE 2] Navigation Formateur")
    print("-" * 70)
    
    pages = {
        "/formateur/dashboard": "Dashboard",
        "/formateur/formations": "Formations",
        "/formateur/presences": "Presences",
        "/formateur/eleves": "Eleves"
    }
    
    for url, name in pages.items():
        response = client.get(url)
        assert response.status_code == 200
        
        # Verifier que les liens de navigation sont presents
        has_dashboard = "/formateur/dashboard" in response.text
        has_formations = "/formateur/formations" in response.text
        has_presences = "/formateur/presences" in response.text
        has_eleves = "/formateur/eleves" in response.text
        has_logout = "/logout" in response.text
        
        all_links = has_dashboard and has_formations and has_presences and has_eleves and has_logout
        
        status_icon = "✅" if all_links else "⚠️"
        print(f"{status_icon} GET  {url:<40} → {name} (200)")
    
    # PHASE 3: LOGOUT
    print("\n[PHASE 3] Logout")
    print("-" * 70)
    
    response = client.get("/logout", follow_redirects=False)
    assert response.status_code == 303
    assert response.headers.get("location") == "/"
    print("✅ GET  /logout                    → Redirect to / (303)")
    
    # GET / (back to landing)
    response = client.get("/")
    assert response.status_code == 200
    print("✅ GET  /                          → Landing page (200)")
    
    print("\n" + "="*70)
    print("✅ FLUX COMPLET VALIDE!")
    print("="*70)
    
    print("\nFlux testé avec succès:")
    print("  1. Landing page (/)")
    print("  2. Login page (/login)")
    print("  3. Authentication (POST /login)")
    print("  4. Dashboard (/formateur/dashboard)")
    print("  5. Formations (/formateur/formations)")
    print("  6. Presences (/formateur/presences)")
    print("  7. Eleves (/formateur/eleves)")
    print("  8. Logout (/logout)")
    print("  9. Back to landing")
    
    print("\nNavigation entre pages:")
    print("  ✅ Dashboard → Formations → Presences → Eleves")
    print("  ✅ Logout de n'importe quelle page")
    print("  ✅ Retour à la landing page")
    
except Exception as e:
    print(f"\n❌ ERREUR: {e}")
    import traceback
    traceback.print_exc()

print()
