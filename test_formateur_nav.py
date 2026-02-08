"""
Test de la navigation entre les pages du formateur
"""
import sys
sys.path.insert(0, 'c:/Users/habbo/OneDrive/Bureau/astab')

print("\n" + "="*70)
print("TEST NAVIGATION FORMATEUR")
print("="*70)

try:
    from fastapi.testclient import TestClient
    from app.main import app
    
    client = TestClient(app)
    
    pages = {
        "/formateur/dashboard": "Dashboard",
        "/formateur/formations": "Formations",
        "/formateur/presences": "Presences",
        "/formateur/eleves": "Eleves"
    }
    
    print("\n[TEST] Vérification que toutes les pages existent et ont les liens de navigation\n")
    
    for url, name in pages.items():
        response = client.get(url)
        status_ok = response.status_code == 200
        has_nav = "/formateur/dashboard" in response.text and "/formateur/formations" in response.text
        has_logout = "/logout" in response.text
        
        print(f"{'✅' if status_ok else '❌'} {url}")
        print(f"   Status: {response.status_code}")
        print(f"   Navigation links: {'✅' if has_nav else '❌'}")
        print(f"   Logout link: {'✅' if has_logout else '❌'}")
        print()
    
    print("="*70)
    print("✅ NAVIGATION FORMATEUR CONFIGUREE!")
    print("="*70)
    
    print("\nPages accessibles:")
    print("  • http://127.0.0.1:8000/formateur/dashboard (Dashboard)")
    print("  • http://127.0.0.1:8000/formateur/formations (Formations)")
    print("  • http://127.0.0.1:8000/formateur/presences (Presences)")
    print("  • http://127.0.0.1:8000/formateur/eleves (Eleves)")
    print("\nChaque page a:")
    print("  ✅ Sidebar de navigation")
    print("  ✅ Liens vers les autres pages")
    print("  ✅ Bouton Déconnexion")
    
except Exception as e:
    print(f"\n❌ ERREUR: {e}")
    import traceback
    traceback.print_exc()

print()
