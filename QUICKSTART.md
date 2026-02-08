# ASTBA Backend 2.0 - Guide de Demarrage Rapide

## Sommaire

1. [Architecture](#architecture)
2. [Installation](#installation)
3. [Demarrage](#demarrage)
4. [Utilisation](#utilisation)
5. [Structure](#structure)

---

## Architecture

### Stack Technique
- **Framework:** FastAPI 0.104.1
- **ORM:** SQLAlchemy 2.0.23
- **Base de Donnees:** MySQL (astba_db)
- **Schemas:** Pydantic 2.5.0
- **Serveur:** Uvicorn

### Schéma de la Base de Donnees

```
eleves (5 colonnes)
  └── inscriptions (4 colonnes)
       ├── presences (6 colonnes)
       └── certificats (5 colonnes)

formations (5 colonnes)
  └── niveaux (4 colonnes)
       └── seances (6 colonnes)
            └── presences (via seance_id)
```

---

## Installation

### 1. Prerequis
- Python 3.9+
- MySQL Server actif
- Base de donnees `astba_db` creee avec le schema

### 2. Cloner/Telecharger
```bash
cd c:\Users\habbo\OneDrive\Bureau\astab
```

### 3. Installer les dependances
```bash
pip install -r requirements.txt
```

Packages installer automatiquement:
- fastapi==0.104.1
- uvicorn[standard]==0.24.0
- sqlalchemy==2.0.23
- pydantic==2.5.0
- pydantic-settings==2.1.0
- python-jose[cryptography]==3.3.0
- passlib[bcrypt]==1.7.4
- python-multipart==0.0.6
- jinja2==3.1.2
- mysql-connector-python==8.2.0
- PyMySQL==1.1.0

---

## Demarrage

### Methode 1: Script Simple (Recommande)

```bash
python start.py
```

Le serveur se lance automatiquement sur **http://127.0.0.1:8000**

### Methode 2: Uvicorn Direct

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Methode 3: Avec Hot Reload

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

---

## Utilisation

### 1. Acces a l'Interface

Ouvrez votre navigateur et allez a:

```
http://127.0.0.1:8000
```

Vous verrez la page d'accueil avec les menus:

- **Dashboard:** Vue d'ensemble des formations et eleves
- **Formations:** Liste de toutes les formations
- **Presences:** Gestion des presences et rattrages
- **API Documentation:** Swagger et ReDoc

### 2. API REST Endpoints

Tous les endpoints sont disponibles sous `/api/formateur`:

#### UC1: Voir les formations
```
GET /api/formateur/formations
```

#### UC2: Voir les niveaux d'une formation
```
GET /api/formateur/formations/{formation_id}/niveaux
```

#### UC3: Voir les seances d'un niveau
```
GET /api/formateur/niveaux/{niveau_id}/seances
```

#### UC4: Voir les eleves d'une formation
```
GET /api/formateur/formations/{formation_id}/eleves
```

#### UC5: Fiche complete d'un eleve
```
GET /api/formateur/inscriptions/{inscription_id}
```

#### UC6: Enregistrer une presence
```
POST /api/formateur/presences
Body: {"inscription_id": 1, "seance_id": 1, "present": true, "rattrapage": false}
```

#### UC7: Modifier une presence
```
PUT /api/formateur/presences/{presence_id}
Body: {"present": true, "rattrapage": false}
```

#### UC8: Rattraper une seance
```
POST /api/formateur/presences/{presence_id}/rattraper
```

#### UC9: Seances manquees
```
GET /api/formateur/inscriptions/{inscription_id}/seances-manquees
```

#### UC10: Historique des presences
```
GET /api/formateur/inscriptions/{inscription_id}/presences?limit=100
```

### 3. Documentation Interactive

Visitez:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc
- **Health Check:** http://127.0.0.1:8000/health

---

## Structure du Projet

```
astab/
├── app/
│   ├── main.py                  # Application FastAPI principale
│   ├── database.py              # Configuration MySQL
│   │
│   ├── models/                  # SQLAlchemy ORM Models
│   │   ├── eleve.py
│   │   ├── formation.py
│   │   ├── niveau.py
│   │   ├── seance.py
│   │   ├── inscription.py
│   │   ├── presence.py
│   │   ├── certificat.py
│   │   └── __init__.py
│   │
│   ├── routers/
│   │   ├── formateur_final.py   # API REST endpoints (10 UC)
│   │   ├── formateur_pages.py   # Pages HTML
│   │   └── __init__.py
│   │
│   ├── schemas.py / schemas_new.py  # Pydantic Schemas
│   │
│   ├── templates/               # Pages HTML Jinja2
│   │   ├── index.html          # Accueil principal
│   │   ├── formateur/
│   │   │   ├── dashboard.html
│   │   │   ├── formations.html
│   │   │   ├── eleve.html
│   │   │   └── presence.html
│   │   └── ...
│   │
│   └── static/                  # CSS, JS, Images
│       ├── css/
│       ├── js/
│       └── ...
│
├── start.py                     # Script pour lancer le serveur
├── run_server.py                # Version interactive
├── test_backend_v2.py           # Tests de connexion
├── test_use_cases.py            # Tests des 10 use cases
├── requirements.txt             # Dependances Python
└── README.md                    # Ce fichier
```

---

## Logique Metier ASTBA

### Validation Automatique

1. **Niveau Valide:** 6/6 seances presentes
   - Rattrapage compte comme present
   - Absence non justifiee = manquee

2. **Formation Valide:** 4 niveaux valides
   - Statut inscription --> "terminee"

3. **Certificat:** Auto-genere a la fin
   - Numero unique
   - Date de generation

### Contraintes

- Une seule presence par (inscription_id, seance_id)
- Un certificat par inscription
- Presences triees par date decroissante

---

## Donnees de Test

La base de donnees contient:

- **2 Formations:** Robotique, Python
- **4 Niveaux** par formation (1-4)
- **6 Seances** par niveau
- **5 Eleves** inscrits
- **3 Inscriptions** actives

### Acces aux Donnees

Pour verifier les donnees dans la base:

```bash
python test_use_cases.py
```

Cela affiche les stats:
- Formation disponibles
- Niveaux par formation
- Eleves inscrits
- Presences enregistrees
- Seances manquees

---

## Tests

### Test 1: Connexion MySQL
```bash
python test_backend_v2.py
```

### Test 2: Use Cases
```bash
python test_use_cases.py
```

### Test 3: API Endpoints
Via Swagger UI: http://127.0.0.1:8000/docs

---

## Erreurs Courantes

### Error: "Connection refused"
- Verifier que MySQL est actif
- Verifier la base `astba_db` existe
- Verifier l'utilisateur `root` sans mot de passe

### Error: "Port 8000 already in use"
- Utiliser un autre port: `python start.py` puis choisir 9000 ou 3000
- Ou: `python -m uvicorn app.main:app --port 9000`

### Error: "Module not found"
- Verifier requirements.txt installe: `pip install -r requirements.txt`
- Verifier Python 3.9+: `python --version`

---

## Verification des 10 Use Cases

Depuis le navigateur:

1. **UC1:** Formations - http://127.0.0.1:8000/formateur/formations
2. **UC2-UC3:** Niveaux/Seances - Clic sur une formation
3. **UC4:** Eleves - http://127.0.0.1:8000/formateur/formations/1/eleves
4. **UC5:** Fiche Eleve - http://127.0.0.1:8000/formateur/inscriptions/1
5. **UC6-UC8:** Presences - http://127.0.0.1:8000/formateur/presences
6. **UC9-UC10:** Historique - http://127.0.0.1:8000/formateur/inscriptions/1/historique

Via API (curl ou Postman):

```bash
# UC1: Formations
curl http://127.0.0.1:8000/api/formateur/formations

# UC2: Niveaux
curl http://127.0.0.1:8000/api/formateur/formations/1/niveaux

# UC3: Seances
curl http://127.0.0.1:8000/api/formateur/niveaux/1/seances

# UC4: Eleves
curl http://127.0.0.1:8000/api/formateur/formations/1/eleves

# UC5: Fiche
curl http://127.0.0.1:8000/api/formateur/inscriptions/1

# UC10: Historique
curl http://127.0.0.1:8000/api/formateur/inscriptions/1/presences
```

---

## Production

### Deployment

Pour deployer en production:

1. Enlever `--reload`
2. Augmenter le nombre de workers
3. Utiliser Gunicorn + Nginx

```bash
gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app
```

### Securite

- Implementer JWT Authentication
- Valider les roles (formateur, admin, etc)
- Chiffrer les mots de passe
- Rate limiting

---

## Support

Pour toute question ou probleme:

1. Verifier les logs Uvicorn
2. Verifier la base de donnees MySQL
3. Consulter les tests: `test_use_cases.py`
4. Consulter la documentation API: `/docs`

---

**ASTBA Backend 2.0 - Ready to Deploy! 🚀**
