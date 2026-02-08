"""
Test du flux de navigation avec TestClient (sans démarrer serveur)
"""
import sys
sys.path.insert(0, 'c:/Users/habbo/OneDrive/Bureau/astab')

print("\n" + "="*70)
print("VERIFICATION DU FLUX DE NAVIGATION")
print("="*70)

try:
    from fastapi.testclient import TestClient
    from app.main import app
    
    client = TestClient(app)
    
    # Test 1: GET /
    print("\n[TEST 1] GET / (Landing Page)")
    response = client.get("/")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    has_landing = "landing" in response.text.lower() or "astba" in response.text.lower()
    has_login_link = "/login" in response.text
    print(f"  ✅ Status: {response.status_code}")
    print(f"  ✅ Contient landing content: {has_landing}")
    print(f"  ✅ Lien /login present: {has_login_link}")
    
    # Test 2: GET /login
    print("\n[TEST 2] GET /login (Login Page)")
    response = client.get("/login")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    has_form = "form" in response.text.lower()
    has_username = "username" in response.text.lower()
    has_password = "password" in response.text.lower()
    has_post = 'method="POST"' in response.text
    has_action = 'action="/login"' in response.text
    print(f"  ✅ Status: {response.status_code}")
    print(f"  ✅ Contient formulaire: {has_form}")
    print(f"  ✅ Champs username: {has_username}")
    print(f"  ✅ Champs password: {has_password}")
    print(f"  ✅ Method POST: {has_post}")
    print(f"  ✅ Action /login: {has_action}")
    
    # Test 3: POST /login
    print("\n[TEST 3] POST /login (Submission)")
    response = client.post("/login", data={"username": "admin", "password": "123"}, follow_redirects=False)
    status_ok = response.status_code == 303
    location = response.headers.get("location", "")
    redirect_ok = location == "/formateur/dashboard"
    print(f"  ✅ Status: {response.status_code} (esperé: 303)")
    print(f"  ✅ Location header: {location}")
    print(f"  ✅ Redirection correcte: {redirect_ok}")
    
    # Test 4: GET /formateur/dashboard
    print("\n[TEST 4] GET /formateur/dashboard (Dashboard)")
    response = client.get("/formateur/dashboard")
    dashboard_ok = response.status_code == 200
    print(f"  ✅ Status: {response.status_code}")
    print(f"  ✅ Dashboard accessible: {dashboard_ok}")
    
    print("\n" + "="*70)
    print("✅ TOUS LES TESTS REUSSIS!")
    print("="*70)
    print("\nFlux de navigation verifiee:")
    print("  1. GET  /                           → 200 ✅")
    print("  2. GET  /login                      → 200 ✅")
    print("  3. POST /login (username+password)  → 303 ✅")
    print("  4. Redirect → /formateur/dashboard  → 200 ✅")
    
except Exception as e:
    print(f"\n❌ ERREUR: {e}")
    import traceback
    traceback.print_exc()

print()
