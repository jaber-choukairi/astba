# Backend ASTBA - Gestion des Présences

## Documentation Complète

### Vue d'ensemble
Ce backend FastAPI gère complètement le système de présences pour l'application ASTBA selon les règles métier ASTBA.

### Use Cases Implémentés

#### UC-F2: Consulter liste des élèves inscrits
**Endpoint:** `GET /api/presence/seances/{seance_id}/eleves`

Liste tous les élèves qui doivent assister à une séance donnée.

**Paramètres:**
- `seance_id` (int): ID de la séance

**Réponse:**
```json
[
  {
    "inscription_id": 1,
    "eleve_id": 10,
    "eleve_nom": "Martin",
    "eleve_prenom": "Sophie",
    "matricule": "EL001",
    "niveau_actuel": 1,
    "presence_status": "absent"
  }
]
```

#### UC-F6: Enregistrer présence/absence
**Endpoint:** `POST /api/presence/enregistrer`

Enregistre ou met à jour la présence d'un élève à une séance.

**Payload:**
```json
{
  "inscription_id": 1,
  "seance_id": 1,
  "present": true,
  "justified_absence": false,
  "notes": "Présent"
}
```

**Réponse:**
```json
{
  "success": true,
  "action": "created",
  "presence_id": 1,
  "status": "present",
  "message": "Présence created: present"
}
```

**Règles métier appliquées:**
- Une présence = (inscription_id, seance_id) UNIQUE (constraint DB)
- Crée ou met à jour (pas de doublons)
- Statut calculé automatiquement: "present", "absent", "justified_absent"

#### UC-F7: Visualiser séances manquées
**Endpoint:** `GET /api/presence/seances-manquees/{inscription_id}`

Liste toutes les séances manquées sans rattrapage.

**Paramètres:**
- `inscription_id` (int): ID inscription

**Réponse:**
```json
[
  {
    "presence_id": 5,
    "inscription_id": 1,
    "eleve_nom": "Martin",
    "eleve_prenom": "Sophie",
    "seance_titre": "Séance 1: Introduction",
    "seance_date": "2024-01-15",
    "niveau_numero": 1,
    "formation_titre": "Python Avancé",
    "jours_ecoules": 3
  }
]
```

**Filtres appliqués:**
- present = FALSE
- rattrapage = FALSE
- date_seance < aujourd'hui (séances passées)

#### UC-F8: Rattraper une séance manquée
**Endpoint:** `POST /api/presence/rattraper`

Enregistre un rattrapage et valide le niveau si critères atteints.

**Payload:**
```json
{
  "inscription_id": 1,
  "seance_id": 1,
  "rattrapage_date": "2024-01-20",
  "notes": "Rattrapage effectué le 20/01"
}
```

**Réponse:**
```json
{
  "success": true,
  "presence_id": 5,
  "rattrapage_registered": true,
  "rattrapage_date": "2024-01-20T00:00:00",
  "niveau_validation": {
    "niveau_id": 1,
    "complete": true,
    "seances_attended": 6,
    "seances_total": 6,
    "progress": "6/6"
  },
  "message": "Rattrapage enregistré avec succès"
}
```

**Règles métier appliquées:**
- rattrapage = TRUE
- rattrapage_date = date du rattrapage
- present = TRUE (le rattrapage compte comme présent)
- status = "makeup"
- **Validation niveau:** Si 6/6 séances présentes → niveau_validation_count++
- **Validation formation:** Si 4 niveaux validés → inscription.is_completed = TRUE

---

### Statistiques et Monitoring

**Endpoint:** `GET /api/presence/stats/inscription/{inscription_id}`

Récupère les statistiques de présence pour une inscription.

**Réponse:**
```json
{
  "inscription_id": 1,
  "total_seances": 24,
  "seances_presentes": 22,
  "seances_absentes": 2,
  "taux_presence": 91.7,
  "niveaux_valides": 3,
  "formation_complete": false,
  "statut": "active"
}
```

---

### Structure des Données

#### Modèles SQLAlchemy

**Inscription** - Lien élève + formation
```
id (PK)
eleve_id (FK) → eleves
formation_id (FK) → formations
niveau_id (FK) → niveaux [current level]
status: "active", "completed", "suspended"
niveau_validation_count: 0-4 [niveaux validés]
is_completed: boolean
completion_date: datetime (nullable)
date_inscription: datetime
created_at, updated_at: datetime
```

**Presence** - Enregistrement présence
```
id (PK)
inscription_id (FK) → inscriptions
seance_id (FK) → seances
UNIQUE(inscription_id, seance_id) [Contrainte métier]

present: boolean
justified_absence: boolean
rattrapage: boolean [TRUE si rattrapage validé]
status: "pending", "present", "absent", "justified_absent", "makeup"
rattrapage_date: datetime (nullable)
notes: string (nullable)

date_recorded: datetime
created_at, updated_at: datetime
```

---

### Règles Métier ASTBA

1. **Unicité Présence**
   - Une présence = (inscription_id, seance_id) unique
   - Impossible d'avoir deux enregistrements pour le même élève/séance
   - Implémentation: Unique constraint DB + logique PUT au lieu de POST

2. **Validation Niveau**
   - 1 Niveau = 6 séances
   - Validation = élève présent à 6/6 séances (présence OU rattrapage)
   - Incrémente `inscription.niveau_validation_count`

3. **Validation Formation**
   - 1 Formation = 4 niveaux
   - Validation = 4 niveaux validés (niveau_validation_count >= 4)
   - Marque `inscription.is_completed = TRUE`
   - Marque `inscription.status = "completed"`

4. **Rattrapage Comptabilisé**
   - Rattrapage = présence validée pour le niveau/formation
   - Ne crée pas une nouvelle présence, met à jour l'existante
   - Compte comme "present" pour calculs validation

---

### Imports Required

```python
from app.models.inscription import Inscription
from app.models.presence import Presence
from app.models.seance import Seance
from app.models.formation import Formation
from app.models.eleve import Eleve
from app.models.user import User
from app.models.niveau import Niveau
from app.database import get_db
from sqlalchemy.orm import Session
from sqlalchemy import and_, func
from fastapi import APIRouter, Depends, HTTPException
from datetime import datetime, date
```

---

### Intégration avec main.py

Pour activer les endpoints de présence, ajouter dans `main.py`:

```python
from app.routers import formateur

app.include_router(
    formateur.router,
    prefix="/api/formateur",
    tags=["formateur"],
    responses={404: {"description": "Not found"}}
)
```

---

### Exemples d'Utilisation JavaScript

```javascript
// UC-F2: Charger élèves pour une séance
async function loadElevesForSeance(seanceId) {
  const response = await fetch(`/api/formateur/api/presence/seances/${seanceId}/eleves`);
  const eleves = await response.json();
  console.log(eleves);
}

// UC-F6: Enregistrer présence
async function registerPresence(inscriptionId, seanceId, present) {
  const response = await fetch(`/api/formateur/api/presence/enregistrer`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      inscription_id: inscriptionId,
      seance_id: seanceId,
      present: present,
      justified_absence: false
    })
  });
  const result = await response.json();
  console.log(result);
}

// UC-F7: Charger séances manquées
async function loadMissedSeances(inscriptionId) {
  const response = await fetch(`/api/formateur/api/presence/seances-manquees/${inscriptionId}`);
  const missed = await response.json();
  console.log(missed);
}

// UC-F8: Enregistrer rattrapage
async function registerMakeup(inscriptionId, seanceId, rattrapageDate) {
  const response = await fetch(`/api/formateur/api/presence/rattraper`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      inscription_id: inscriptionId,
      seance_id: seanceId,
      rattrapage_date: rattrapageDate,
      notes: "Rattrapage manuel"
    })
  });
  const result = await response.json();
  console.log(result);
}

// Statistiques
async function getPresenceStats(inscriptionId) {
  const response = await fetch(`/api/formateur/api/presence/stats/inscription/${inscriptionId}`);
  const stats = await response.json();
  console.log(stats);
}
```

---

### Tests SQL

```sql
-- Vérifier unicité présence
SELECT inscription_id, seance_id, COUNT(*) 
FROM presences 
GROUP BY inscription_id, seance_id 
HAVING COUNT(*) > 1;

-- Compter présences d'une inscription
SELECT COUNT(*) as total,
       SUM(CASE WHEN present OR rattrapage THEN 1 ELSE 0 END) as attended
FROM presences
WHERE inscription_id = 1;

-- Vérifier niveaux validés
SELECT niveau_validation_count, COUNT(*)
FROM inscriptions
GROUP BY niveau_validation_count;

-- Formations complétées
SELECT COUNT(*) FROM inscriptions WHERE is_completed = TRUE;
```

---

### Erreurs Gérées

- `404 Inscription non trouvée`
- `404 Séance non trouvée`
- `404 Enregistrement de présence non trouvé`

---

### Performances

- Index sur: `inscription_id`, `seance_id` dans presences
- Jointures optimisées sur formations, niveaux, élèves
- Requêtes groupées pour stats (GROUP BY, aggregates)

---

**Version:** 1.0  
**Date:** Février 2024  
**Status:** Production Ready
