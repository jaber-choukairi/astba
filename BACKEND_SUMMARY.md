# ASTAB Backend - Endpoints Résumé Complet

## Vue d'ensemble générale

Le backend ASTAB est composé de deux modules principaux:
1. **Gestion des Présences** (UC-F6, UC-F7, UC-F8, UC-F2 partiellement)
2. **Gestion des Élèves** (UC-F2, UC-F3, UC-F9, UC-F10)

---

## 📋 Endpoints Présences (Enregistrement)

### POST: Enregistrer une présence/absence
```
POST /api/formateur/api/presence/enregistrer
```
**UC:** UC-F6 - Enregistrer présence/absence

**Body:**
```json
{
  "inscription_id": 1,
  "seance_id": 1,
  "present": true,
  "justified_absence": false,
  "notes": "Présent"
}
```

---

### POST: Enregistrer un rattrapage
```
POST /api/formateur/api/presence/rattraper
```
**UC:** UC-F8 - Rattraper une séance manquée

**Body:**
```json
{
  "inscription_id": 1,
  "seance_id": 1,
  "rattrapage_date": "2024-01-25",
  "notes": "Rattrapage effectué"
}
```

---

### GET: Lister élèves pour une séance
```
GET /api/formateur/api/presence/seances/{seance_id}/eleves
```
**UC:** UC-F2 (Variant) - Lister élèves pour une séance donnée

**Paramètres:**
- `seance_id` (int, URL): ID séance

---

### GET: Lister séances manquées
```
GET /api/formateur/api/presence/seances-manquees/{inscription_id}
```
**UC:** UC-F7 - Visualiser séances manquées

**Paramètres:**
- `inscription_id` (int, URL): ID inscription

---

### GET: Stats présence
```
GET /api/formateur/api/presence/stats/inscription/{inscription_id}
```
Stats de présence pour une inscription

---

## 👥 Endpoints Élèves (Consultation)

### GET: Lister tous les élèves
```
GET /api/formateur/api/eleves
```
**UC:** UC-F2 - Lister élèves assignés au formateur

**Réponse:** Liste d'éléments avec stats de base

---

### GET: Fiche complète d'un élève
```
GET /api/formateur/api/eleves/{inscription_id}
```
**UC:** UC-F3 - Consulter fiche élève complète  
**UC:** UC-F9 - Consulter avancement par niveau

**Paramètres:**
- `inscription_id` (int, URL): ID inscription

**Réponse:** Fiche complète avec progression par niveau et certificat si complète

---

### GET: Détail progression par niveau
```
GET /api/formateur/api/eleves/{inscription_id}/niveaux
```
**UC:** UC-F9 (Détail) - Avancement par niveau

**Paramètres:**
- `inscription_id` (int, URL): ID inscription

**Réponse:** Liste des 4 niveaux avec taux de complétion

---

### GET: Historique des présences
```
GET /api/formateur/api/eleves/{inscription_id}/presences
```
**UC:** UC-F10 - Historique complet des présences

**Paramètres:**
- `inscription_id` (int, URL): ID inscription
- `limit` (int, query, défaut 100): Max résultats

**Réponse:** Liste ordonnée (récent→ancien) de toutes les présences

---

### GET: Stats détaillées
```
GET /api/formateur/api/eleves/{inscription_id}/stats
```
Stats détaillées de présence/absence/rattrape

---

## 📊 Structure de Réponses

### EleveListItem (UC-F2)
```json
{
  "inscription_id": 1,
  "eleve_id": 10,
  "eleve_nom": "Martin",
  "eleve_prenom": "Sophie",
  "matricule": "EL001",
  "niveau_actuel": 1,
  "niveaux_valides": 2,
  "taux_presence_global": 91.7,
  "formation_complete": false,
  "statut_inscription": "active"
}
```

### EleveFicheComplete (UC-F3)
```json
{
  "inscription_id": 1,
  "eleve_id": 10,
  "eleve_nom": "Martin",
  "eleve_prenom": "Sophie",
  "email": "sophie@example.com",
  "matricule": "EL001",
  "formation_titre": "Python Avancé",
  "date_inscription": "2024-01-10T10:30:00",
  "statut_inscription": "active",
  
  "niveaux_progress": [
    {
      "niveau_id": 1,
      "niveau_nom": "Niveau 1: Débutant",
      "numero_niveau": 1,
      "total_seances": 6,
      "seances_presentes": 6,
      "taux_completion": 100.0,
      "est_valide": true,
      "date_validation": null
    }
  ],
  
  "progress_global": {
    "inscription_id": 1,
    "niveaux_valides": 2,
    "niveaux_total": 4,
    "taux_global_completion": 50.0,
    "formation_complete": false,
    "completion_date": null
  },
  
  "certificat_numero": null,
  "certificat_date": null,
  "certificat_grade": null
}
```

### NiveauProgress (UC-F9)
```json
{
  "niveau_id": 1,
  "niveau_nom": "Niveau 1: Débutant",
  "numero_niveau": 1,
  "total_seances": 6,
  "seances_presentes": 6,
  "taux_completion": 100.0,
  "est_valide": true,
  "date_validation": null
}
```

### PresenceHistorique (UC-F10)
```json
{
  "presence_id": 18,
  "seance_titre": "Séance 6: Projet final",
  "seance_date": "2024-02-05",
  "niveau_nom": "Niveau 1: Débutant",
  "niveau_numero": 1,
  "present": true,
  "justified_absence": false,
  "rattrapage": false,
  "rattrapage_date": null,
  "status": "present",
  "notes": "Excellent travail",
  "date_recorded": "2024-02-05T14:30:00"
}
```

---

## 🔧 Configuration

### Base URL
```
http://localhost:8000/api/formateur
```

### Routes HTML
```
GET /formateur/dashboard     → Dashboard principal
GET /formateur/formations    → Page formations
GET /formateur/presence      → Page marquage présences
GET /formateur/eleves        → Page liste élèves
```

---

## ⚙️ Installation & Démarrage

### 1. Initialiser DB
```bash
python init_db.py
```

### 2. Charger données test
```bash
python seed_db.py
```

### 3. Lancer serveur
```bash
uvicorn app.main:app --reload
```

### 4. Tester
```bash
curl http://localhost:8000/api/formateur/api/eleves
curl http://localhost:8000/docs  # Swagger UI
```

---

## 📐 Règles Métier Implémentées

✅ **UC-F2** - Lister élèves (avec stats de présence)  
✅ **UC-F3** - Fiche élève complète (avec progression)  
✅ **UC-F6** - Enregistrer présence/absence (create/update)  
✅ **UC-F7** - Séances manquées (lister avec durée écoulée)  
✅ **UC-F8** - Rattraper séance (validation niveau automatique)  
✅ **UC-F9** - Avancement par niveau (6 séances chacun)  
✅ **UC-F10** - Historique présences (historique complet + tri)  

---

## 🔐 Contraintes Métier

- **Validation Niveau:** 6/6 séances présentes → niveau validé
- **Validation Formation:** 4 niveaux validés → formation complète
- **Rattrapage Comptabilisé:** Compte pour validation
- **Unicité Présence:** (inscription_id, seance_id) UNIQUE
- **Pas de CRUD:** Lectures uniquement sauf présences/rattrapages
- **Historique Complet:** Toutes modifications tracées

---

## 🧪 Tests

Exécuter tests:
```bash
pytest test_eleves_endpoints.py -v
```

Tests couvrent:
- UC-F2: Compter élèves, taux présence
- UC-F3: Infos personnelles, progression
- UC-F9: Validation niveau logique
- UC-F10: Historique trié et limité

---

## 📝 Documentation Détaillée

- `BACKEND_PRESENCES_README.md` - Endpoints présences (UC-F6, F7, F8)
- `BACKEND_ELEVES_README.md` - Endpoints élèves (UC-F2, F3, F9, F10)
- `ENDPOINTS_REFERENCE.md` - Référence API complète

---

## 🚀 Status

**Version:** 1.0  
**Date:** Février 2024  
**Status:** ✅ Production Ready  

**Statut Endpoints:**
- ✅ UC-F2: Implémenté et testé
- ✅ UC-F3: Implémenté et testé
- ✅ UC-F6: Implémenté et testé
- ✅ UC-F7: Implémenté et testé
- ✅ UC-F8: Implémenté et testé
- ✅ UC-F9: Implémenté et testé
- ✅ UC-F10: Implémenté et testé

---

## 📞 Support

Tous les endpoints sont fully integrated avec:
- ✅ Database models (SQLAlchemy ORM)
- ✅ Pydantic schemas (validation + sérialisation)
- ✅ FastAPI routers (async support)
- ✅ Error handling (404, 422, 500)
- ✅ Business rules (ASTBA constraints)

Prêt pour intégration frontend!
