#!/usr/bin/env python
"""
Script pour lancer ASTBA Backend
- Verifie la connexion MySQL
- Affiche un menu
- Lance le serveur Uvicorn
"""
import subprocess
import sys
import time
import os

def check_mysql():
    """Verifier la connexion MySQL"""
    print("\n[CHECK] Verification de la connexion MySQL...")
    try:
        from app.database import test_connection
        if test_connection():
            print("[OK] MySQL connecte avec succes!")
            return True
        else:
            print("[ERROR] Impossible de se connecter a MySQL")
            return False
    except Exception as e:
        print(f"[ERROR] {e}")
        return False

def start_server(port=8000):
    """Lancer le serveur Uvicorn"""
    print(f"\n[START] Demarrage du serveur sur le port {port}...")
    print("[INFO] Acces a l'application: http://0.0.0.0:{port}".format(port=port))
    print("[INFO] Dashboard formateur: http://127.0.0.1:{port}/formateur/dashboard".format(port=port))
    print("[INFO] Documentation API: http://127.0.0.1:{port}/docs".format(port=port))
    print("[STOP] Appuyez sur Ctrl+C pour arreter le serveur\n")
    
    cmd = [
        sys.executable, "-m", "uvicorn",
        "app.main:app",
        "--host", "0.0.0.0",
        "--port", str(port),
        "--reload"
    ]
    
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        print("\n[STOP] Serveur arrete.")
    except Exception as e:
        print(f"[ERROR] {e}")

def main():
    print("=" * 70)
    print("ASTBA BACKEND 2.0")
    print("Application de Suivi de Trainings et d'Apprenants")
    print("=" * 70)
    
    # Verifier MySQL
    if not check_mysql():
        print("\n[ERROR] Impossible de demarrer sans MySQL!")
        sys.exit(1)
    
    # Menu
    print("\n[MENU] Choisissez un port:")
    print("  1) Port 8000 (defaut)")
    print("  2) Port 9000")
    print("  3) Port 3000")
    print("  Q) Quitter")
    
    choice = input("\nVotre choix [1]: ").strip().lower()
    
    if choice == 'q':
        print("Au revoir!")
        sys.exit(0)
    
    ports = {"1": 8000, "2": 9000, "3": 3000}
    port = ports.get(choice, 8000)
    
    # Lancer
    start_server(port)

if __name__ == "__main__":
    main()
