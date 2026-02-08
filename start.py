#!/usr/bin/env python
"""
Simple script pour lancer ASTBA Backend
"""
import subprocess
import sys

# Verifier MySQL d'abord
print("\n[CHECK] MySQL Connection...")
try:
    from app.database import test_connection
    if not test_connection():
        print("[ERROR] Cannot connect to MySQL!")
        sys.exit(1)
    print("[OK] MySQL is ready!\n")
except Exception as e:
    print(f"[ERROR] {e}")
    sys.exit(1)

# Lancer Uvicorn
print("Starting ASTBA Backend on http://127.0.0.1:8000")
print("Access the application in your browser:")
print("  - Home: http://127.0.0.1:8000")
print("  - Dashboard: http://127.0.0.1:8000/formateur/dashboard")
print("  - API Docs: http://127.0.0.1:8000/docs")
print("\nPress Ctrl+C to stop the server\n")

subprocess.run([
    sys.executable, "-m", "uvicorn",
    "app.main:app",
    "--host", "127.0.0.1",
    "--port", "8000"
])
