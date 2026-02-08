# 📚 ASTBA – Application de Suivi des Formations

ASTBA est une application web de gestion et de suivi des formations, développée avec **FastAPI**, **SQLAlchemy** et **MySQL**.  
Elle permet de gérer les **utilisateurs**, **formations**, **niveaux**, **séances**, **présences** et **certificats**, avec une interface web basée sur **Jinja2**.

---

## 🚀 Fonctionnalités principales

### 👥 Gestion des utilisateurs
- Authentification (login)
- Rôles :
  - Admin
  - Responsable
  - Formateur
 

### 📚 Gestion des formations
- Création et suivi des formations
- Association formateur ↔ formation
- Gestion des niveaux et séances

### 📝 Suivi pédagogique
- Inscription des élèves
- Gestion des présences
- Calcul du suivi et de l’avancement

### 📊 Dashboard
- Statistiques globales
- Taux de présence
- Répartition des formateurs
- Dernières affectations

---

## 🛠️ Stack technique

### Backend
- **Python 3.10+**
- **FastAPI**
- **SQLAlchemy**
- **MySQL / MariaDB**
- **Pydantic**
- **JWT (python-jose)**
- **Passlib / bcrypt**

### Frontend
- **HTML / CSS**
- **Jinja2**
- **Chart.js**
- **Lucide Icons**

---

## 📂 Structure du projet

astba/
│
├── app/
│ ├── main.py
│ ├── database.py
│ ├── init_db.py
│ │
│ ├── core/
│ │ ├── config.py
│ │ └── security.py
│ │
│ ├── models/
│ │ ├── user.py
│ │ ├── formation.py
│ │ ├── niveau.py
│ │ ├── seance.py
│ │ ├── eleve.py
│ │ ├── presence.py
│ │ └── certificat.py
│ │
│ ├── routers/
│ │ ├── auth.py
│ │ ├── admin.py
│ │ ├── responsable.py
│ │ └── formateur.py
│ │
│ ├── templates/
│ │ └── auth/
│ │ └── login.html
│ │
│ └── static/
│
├── requirements.txt
└── README.md


---

## ⚙️ Installation et configuration

### 1️⃣ Cloner le projet
```bash
git clone https://github.com/ton-repo/astba.git
cd astba
2️⃣ Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate   # Linux / Mac
.venv\Scripts\activate      # Windows
3️⃣ Installer les dépendances
pip install -r requirements.txt
🗄️ Configuration de la base de données
Dans app/core/config.py ou .env :

DATABASE_URL=mysql+pymysql://root:password@127.0.0.1:3306/astba_db
SECRET_KEY=super-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
Créer la base de données MySQL :

CREATE DATABASE astba_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
🧱 Initialisation de la base de données
Le script init_db.py :

Crée toutes les tables

Insère des données de test

Crée des comptes par défaut

python app/init_db.py
⚠️ Attention : cette commande supprime les données existantes si reset=True.

🔐 Comptes de test
Rôle	Login	Mot de passe
Admin	admin	admin123
Responsable	marie.dupont	responsable123
Formateur	jean.martin	formateur123
Élève	ahmed.ben.ali	eleve123
▶️ Lancer l’application
uvicorn app.main:app --reload
Accès :

API : http://127.0.0.1:8000

Docs Swagger : http://127.0.0.1:8000/docs

Login : http://127.0.0.1:8000/login

📌 À venir / améliorations
Authentification JWT complète

Gestion des inscriptions

Gestion des certificats PDF

Permissions avancées par rôle

Frontend React (optionnel)

👨‍💻 Auteur
Projet réalisé dans un cadre pédagogique (application de gestion de formations).

📄 Licence
Projet open-source – usage éducatif


---

Si tu veux, je peux aussi :
- ✅ te faire un **README plus court (version prof / soutenance)**
- ✅ te faire un **README en anglais**
- ✅ adapter le README **exactement au cahier des charges**

Dis-moi 👌
