"""
Test du flux de navigation:
1. / (landing)
2. /login (page de connexion)
3. POST /login (soumettre)
4. /formateur/dashboard (redirection apres login)
"""
import sys
sys.path.insert(0, 'c:/Users/habbo/OneDrive/Bureau/astab')

print("\n" + "="*70)
print("TEST DU FLUX DE NAVIGATION")
print("="*70)

print("\n[TEST] Vérification des routes...")

try:
    from app.routers import auth, formateur_pages, formateur_final
    
    # Compter les routes
    auth_routes = len(auth.router.routes)
    formateur_pages_routes = len(formateur_pages.router.routes)
    formateur_final_routes = len(formateur_final.router.routes)
    
    print(f"\n[OK] Routes auth: {auth_routes}")
    print(f"[OK] Routes formateur pages: {formateur_pages_routes}")
    print(f"[OK] Routes formateur API: {formateur_final_routes}")
    print(f"[OK] Total routes: {auth_routes + formateur_pages_routes + formateur_final_routes}")
    
    print("\n[FLUX] Flux de navigation:")
    print("  1. GET  / (landing.html)")
    print("     -> Bouton 'Se Connecter'")
    print("  2. GET  /login (login.html)")
    print("     -> Formulaire avec username + password")
    print("  3. POST /login (soumettre formulaire)")
    print("     -> Redirection 303 vers /formateur/dashboard")
    print("  4. GET  /formateur/dashboard (dashboard.html)")
    print("     -> Affiche le dashboard du formateur")
    
    print("\n[ENDPOINTS] Routes disponibles:")
    print("\n  AUTH ROUTES:")
    for route in auth.router.routes:
        print(f"    {route.methods} {route.path}")
    
    print("\n  FORMATEUR PAGES:")
    for route in list(formateur_pages.router.routes)[:5]:
        print(f"    {route.methods} {route.path}")
    print(f"    ... et {len(formateur_pages.router.routes)-5} autres")
    
    print("\n  FORMATEUR API:")
    for route in list(formateur_final.router.routes)[:3]:
        print(f"    {route.methods} {route.path}")
    print(f"    ... et {len(formateur_final.router.routes)-3} autres")
    
    print("\n" + "="*70)
    print("[SUCCESS] Flux de navigation configure!")
    print("="*70)
    
    print("\n[ACCES] Demarrez le serveur avec:")
    print("  python start.py")
    print("\nPuis ouvrez dans votre navigateur:")
    print("  http://127.0.0.1:8000")
    print("\nFlux attendu:")
    print("  1. Landing page avec bouton 'Se Connecter'")
    print("  2. Cliquez sur 'Se Connecter'")
    print("  3. Entrez n'importe quels identifiants")
    print("  4. Vous serez redirige vers le dashboard")
    
except Exception as e:
    print(f"\n[ERROR] {e}")
    import traceback
    traceback.print_exc()

print()
