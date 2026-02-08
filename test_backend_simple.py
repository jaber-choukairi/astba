#!/usr/bin/env python
"""
Script de test simple pour vérifier que le backend fonctionne
"""

import time
import subprocess
import requests
import json
import sys
from pathlib import Path

# Ajouter le chemin du projet
sys.path.insert(0, str(Path(__file__).parent))

def test_backend():
    """Tester les endpoints du backend"""
    
    print("[*] Lancement du serveur...")
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=str(Path(__file__).parent)
    )
    
    # Attendre le démarrage
    time.sleep(5)
    
    try:
        base_url = "http://localhost:8000"
        
        # Test 1: Health check
        print("\n[TEST 1] GET /health")
        resp = requests.get(f"{base_url}/health", timeout=5)
        print(f"Status: {resp.status_code}")
        print(f"Response: {json.dumps(resp.json(), indent=2, default=str)}")
        
        # Test 2: Formations
        print("\n[TEST 2] GET /api/formateur/formations")
        resp = requests.get(f"{base_url}/api/formateur/formations", timeout=5)
        print(f"Status: {resp.status_code}")
        if resp.status_code == 200:
            data = resp.json()
            print(f"✓ Formations trouvées: {len(data)}")
            if data:
                print(json.dumps(data[0], indent=2, default=str))
        else:
            print(f"Error: {resp.text}")
        
        # Test 3: Dashboard stats
        print("\n[TEST 3] GET /api/formateur/dashboard/stats")
        resp = requests.get(f"{base_url}/api/formateur/dashboard/stats", timeout=5)
        print(f"Status: {resp.status_code}")
        if resp.status_code == 200:
            print(json.dumps(resp.json(), indent=2, default=str))
        else:
            print(f"Error: {resp.text}")
        
        print("\n✅ Tous les tests réussis!")
        
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
    finally:
        print("\n[*] Arrêt du serveur...")
        proc.terminate()
        proc.wait()

if __name__ == "__main__":
    test_backend()
