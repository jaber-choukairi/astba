"""
Test complet du flux de navigation:
1. GET  /           -> landing.html
2. GET  /login      -> login.html  
3. POST /login      -> redirection /formateur/dashboard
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
    assert "landing" in response.text.lower() or "astba" in response.text.lower()
    assert "/login" in response.text, "Landing page doit avoir lien vers /login"
    print(f"  ✅ Status: {response.status_code}")
    print(f"  ✅ Contient landing.html")
    print(f"  ✅ Lien /login present")
    
    # Test 2: GET /login
    print("\n[TEST 2] GET /login (Login Page)")
    response = client.get("/login")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    assert "form" in response.text.lower() or "connexion" in response.text.lower()
    assert "username" in response.text.lower(), "Form doit avoir champ username"
    assert "password" in response.text.lower(), "Form doit avoir champ password"
    assert 'method="POST"' in response.text, "Form doit etre en POST"
    assert 'action="/login"' in response.text, "Form action doit etre /login"
    print(f"  ✅ Status: {response.status_code}")
    print(f"  ✅ Contient formulaire POST")
    print(f"  ✅ Champs username et password presents")
    print(f"  ✅ Action = /login")
    
    # Test 3: POST /login avec identifiants valides
    print("\n[TEST 3] POST /login (Submission)")
    response = client.post("/login", data={"username": "admin", "password": "123"}, follow_redirects=False)
    assert response.status_code == 303, f"Expected 303 redirect, got {response.status_code}"
    assert response.headers.get("location") == "/formateur/dashboard", f"Expected redirect to /formateur/dashboard, got {response.headers.get('location')}"
    print(f"  ✅ Status: {response.status_code} (Redirect)")
    print(f"  ✅ Redirection vers: {response.headers.get('location')}")
    
    # Test 4: Verifier que /formateur/dashboard existe
    print("\n[TEST 4] GET /formateur/dashboard (Dashboard)")
    response = client.get("/formateur/dashboard")
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    print(f"  ✅ Status: {response.status_code}")
    print(f"  ✅ Dashboard accessible")
    
    print("\n" + "="*70)
    print("✅ TOUS LES TESTS REUSSIS!")
    print("="*70)
    print("\nFlux de navigation valide:")
    print("  1. / (Landing) ✅")
    print("  2. /login (Login Form) ✅")
    print("  3. POST /login → /formateur/dashboard ✅")
    print("  4. /formateur/dashboard (Dashboard) ✅")
    
except Exception as e:
    print(f"\n❌ ERREUR: {e}")
    import traceback
    traceback.print_exc()

print()
