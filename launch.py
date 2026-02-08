#!/usr/bin/env python
"""
ASTBA Backend Launcher
======================================================================
Démarre le serveur FastAPI correctement avec diagnostics détaillés
"""

import sys
import subprocess
from pathlib import Path
import socket
import time
import os

def find_free_port(start_port=8000):
    """Trouver un port libre"""
    for port in range(start_port, start_port + 10):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('127.0.0.1', port))
                return port
        except OSError:
            continue
    return None

def main():
    # Configuration
    project_root = Path(__file__).parent.absolute()
    port = find_free_port(8000)
    
    if not port:
        print("[ERROR] Aucun port disponible entre 8000-8009")
        sys.exit(1)
    
    # Afficher les infos
    print("\n" + "="*70)
    print("ASTBA Backend - Launcher")
    print("="*70)
    print(f"📁 Project Root: {project_root}")
    print(f"🐍 Python: {sys.executable}")
    print(f"🌐 Server: http://127.0.0.1:{port}")
    print(f"📚 Docs: http://127.0.0.1:{port}/docs")
    print(f"🔄 Reload: Disabled (production mode)")
    print("="*70)
    
    # Commande CORRECTE - Sans --reload pour éviter les problèmes
    cmd = [
        sys.executable,
        "-m", "uvicorn",
        "app.main:app",
        "--host", "127.0.0.1",
        "--port", str(port),
        "--log-level", "info"
    ]
    
    print(f"\n📋 Command: {' '.join(cmd)}")
    print("\n" + "-"*70 + "\n")
    
    # Variables d'environnement
    env = os.environ.copy()
    env['PYTHONUNBUFFERED'] = '1'
    
    try:
        # Lancer avec cwd correct
        subprocess.run(cmd, cwd=str(project_root), env=env, check=False)
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
