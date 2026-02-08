# Backend ASTBA - Gestion des Élèves

## Documentation Endpoints Élèves

### Vue d'ensemble
Ce backend gère complètement le suivi des élèves pour l'application ASTBA selon les règles métier ASTBA.

### Use Cases Implémentés

#### UC-F2: Lister tous les élèves
**Endpoint:** `GET /api/formateur/api/eleves`

Liste tous les élèves inscrits aux formations du formateur avec leurs statistiques.

**Paramètres:** Aucun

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
    "niveaux_valides": 2,
    "taux_presence_global": 91.7,
    "formation_complete": false,
    "statut_inscription": "active"
  },
  {
    "inscription_id": 2,
    "eleve_id": 11,
    "eleve_nom": "Dubois",
    "eleve_prenom": "Lucas",
    "matricule": "EL002",
    "niveau_actuel": 1,
    "niveaux_valides": 1,
    "taux_presence_global": 75.5,
    "formation_complete": false,
    "statut_inscription": "active"
  }
]
```

**Données retournées par élève:**
- `inscription_id`: ID de l'inscription (clé primaire)
- `eleve_id`: ID de l'élève
- `eleve_nom` / `eleve_prenom`: Nom et prénom
- `matricule`: Numéro étudiant
- `niveau_actuel`: Niveau actuellement suivi (1-4)
- `niveaux_valides`: Nombre de niveaux complétés
- `taux_presence_global`: % de présence sur toute la formation
- `formation_complete`: true si tous les 4 niveaux validés
- `statut_inscription`: "active", "completed", "suspended"

---

#### UC-F3: Fiche complète d'un élève avec avancement par niveau
**Endpoint:** `GET /api/formateur/api/eleves/{inscription_id}`

Récupère la fiche complète d'un élève avec progression détaillée par niveau.

**Paramètres:**
- `inscription_id` (int, URL): ID de l'inscription

**Exemple:**
```bash
curl -X GET "http://localhost:8000/api/formateur/api/eleves/1"
```

**Réponse (200 OK):**
```json
{
  "inscription_id": 1,
  "eleve_id": 10,
  "eleve_nom": "Martin",
  "eleve_prenom": "Sophie",
  "email": "sophie.martin@example.com",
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
    },
    {
      "niveau_id": 2,
      "niveau_nom": "Niveau 2: Intermédiaire",
      "numero_niveau": 2,
      "total_seances": 6,
      "seances_presentes": 5,
      "taux_completion": 83.3,
      "est_valide": true,
      "date_validation": null
    },
    {
      "niveau_id": 3,
      "niveau_nom": "Niveau 3: Avancé",
      "numero_niveau": 3,
      "total_seances": 6,
      "seances_presentes": 3,
      "taux_completion": 50.0,
      "est_valide": false,
      "date_validation": null
    },
    {
      "niveau_id": 4,
      "niveau_nom": "Niveau 4: Expert",
      "numero_niveau": 4,
      "total_seances": 6,
      "seances_presentes": 0,
      "taux_completion": 0.0,
      "est_valide": false,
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

**Règles appliquées:**
- Validation niveau = 6/6 séances présentes
- Validation formation = 4 niveaux validés
- Rattrapage comptabilisé comme "présent"

**Cas formation complète:**
```json
{
  ...
  "progress_global": {
    "niveaux_valides": 4,
    "niveaux_total": 4,
    "taux_global_completion": 100.0,
    "formation_complete": true,
    "completion_date": "2024-02-05T15:45:00"
  },
  "certificat_numero": "CERT-2024-0001",
  "certificat_date": "2024-02-05T15:45:00",
  "certificat_grade": 92.5
}
```

---

#### UC-F9: Avancement par niveau (Détail)
**Endpoint:** `GET /api/formateur/api/eleves/{inscription_id}/niveaux`

Obtient les détails de progression pour chaque niveau.

**Paramètres:**
- `inscription_id` (int, URL): ID inscription

**Exemple:**
```bash
curl -X GET "http://localhost:8000/api/formateur/api/eleves/1/niveaux"
```

**Réponse:**
```json
[
  {
    "niveau_id": 1,
    "niveau_nom": "Niveau 1: Débutant",
    "numero_niveau": 1,
    "total_seances": 6,
    "seances_presentes": 6,
    "taux_completion": 100.0,
    "est_valide": true,
    "date_validation": null
  },
  {
    "niveau_id": 2,
    "niveau_nom": "Niveau 2: Intermédiaire",
    "numero_niveau": 2,
    "total_seances": 6,
    "seances_presentes": 5,
    "taux_completion": 83.3,
    "est_valide": true,
    "date_validation": null
  },
  ...
]
```

---

#### UC-F10: Historique complet des présences
**Endpoint:** `GET /api/formateur/api/eleves/{inscription_id}/presences`

Récupère l'historique chronologique complet des présences.

**Paramètres:**
- `inscription_id` (int, URL): ID inscription
- `limit` (int, query, défaut 100): Max résultats

**Exemple:**
```bash
curl -X GET "http://localhost:8000/api/formateur/api/eleves/1/presences?limit=50"
```

**Réponse (ordonnée du plus récent au plus ancien):**
```json
[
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
  },
  {
    "presence_id": 17,
    "seance_titre": "Séance 5: Consolidation",
    "seance_date": "2024-02-03",
    "niveau_nom": "Niveau 1: Débutant",
    "niveau_numero": 1,
    "present": false,
    "justified_absence": false,
    "rattrapage": true,
    "rattrapage_date": "2024-02-04",
    "status": "makeup",
    "notes": "Rattrapage effectué",
    "date_recorded": "2024-02-04T10:00:00"
  },
  {
    "presence_id": 16,
    "seance_titre": "Séance 4: Exercices",
    "seance_date": "2024-02-01",
    "niveau_nom": "Niveau 1: Débutant",
    "numero_niveau": 1,
    "present": true,
    "justified_absence": false,
    "rattrapage": false,
    "rattrapage_date": null,
    "status": "present",
    "notes": null,
    "date_recorded": "2024-02-01T15:45:00"
  }
]
```

**Statuts possibles:**
- `present`: Présent à la séance
- `absent`: Absent injustifié
- `justified_absent`: Absence justifiée
- `makeup`: Rattrapage effectué

---

### Endpoints Complémentaires

#### Stats détaillées d'un élève
**Endpoint:** `GET /api/formateur/api/eleves/{inscription_id}/stats`

Récupère les statistiques détaillées de présence.

**Réponse:**
```json
{
  "inscription_id": 1,
  "total_seances": 24,
  "seances_presentes": 22,
  "seances_absentes": 2,
  "absences_justifiees": 0,
  "rattrapages_effectues": 1,
  "taux_presence": 91.7,
  "niveaux_valides": 2,
  "formation_complete": false,
  "status": "active"
}
```

---

## Règles Métier ASTBA Respectées

✅ **Pas de création/suppression**: Endpoints GET uniquement  
✅ **Validation Niveau**: 6/6 séances présentes  
✅ **Validation Formation**: 4 niveaux validés  
✅ **Rattrapage Comptabilisé**: Compte comme présence  
✅ **Historique Complet**: Tous les enregistrements conservés  
✅ **Calcul Automatique**: Taux, statuts, validations  

---

## Schémas Pydantic

### EleveListItem
```python
{
  "inscription_id": int,
  "eleve_id": int,
  "eleve_nom": str,
  "eleve_prenom": str,
  "matricule": str,
  "niveau_actuel": int,
  "niveaux_valides": int,
  "taux_presence_global": float,
  "formation_complete": bool,
  "statut_inscription": str
}
```

### EleveFicheComplete
```python
{
  "inscription_id": int,
  "eleve_id": int,
  "eleve_nom": str,
  "eleve_prenom": str,
  "email": str,
  "matricule": str,
  "formation_titre": str,
  "date_inscription": datetime,
  "statut_inscription": str,
  "niveaux_progress": List[NiveauProgress],
  "progress_global": EleveProgressGlobal,
  "certificat_numero": Optional[str],
  "certificat_date": Optional[datetime],
  "certificat_grade": Optional[float]
}
```

### NiveauProgress
```python
{
  "niveau_id": int,
  "niveau_nom": str,
  "numero_niveau": int,
  "total_seances": int,
  "seances_presentes": int,
  "taux_completion": float,
  "est_valide": bool,
  "date_validation": Optional[datetime]
}
```

### PresenceHistorique
```python
{
  "presence_id": int,
  "seance_titre": str,
  "seance_date": Optional[date],
  "niveau_nom": str,
  "niveau_numero": int,
  "present": bool,
  "justified_absence": bool,
  "rattrapage": bool,
  "rattrapage_date": Optional[date],
  "status": str,
  "notes": Optional[str],
  "date_recorded": datetime
}
```

---

## Cas d'usage Client (JavaScript)

### Charger liste élèves
```javascript
async function loadElevesList() {
  const response = await fetch(`/api/formateur/api/eleves`);
  const eleves = await response.json();
  
  eleves.forEach(eleve => {
    console.log(`${eleve.eleve_nom} ${eleve.eleve_prenom} - ${eleve.taux_presence_global}%`);
  });
}
```

### Charger fiche élève
```javascript
async function loadEleveFiche(inscriptionId) {
  const response = await fetch(`/api/formateur/api/eleves/${inscriptionId}`);
  const fiche = await response.json();
  
  console.log(`${fiche.eleve_nom} ${fiche.eleve_prenom}`);
  console.log(`Formation: ${fiche.formation_titre}`);
  console.log(`Niveaux validés: ${fiche.progress_global.niveaux_valides}/4`);
  
  fiche.niveaux_progress.forEach(niveau => {
    console.log(`${niveau.niveau_nom}: ${niveau.taux_completion}%`);
  });
}
```

### Charger historique présences
```javascript
async function loadPresenceHistory(inscriptionId) {
  const response = await fetch(`/api/formateur/api/eleves/${inscriptionId}/presences?limit=50`);
  const presences = await response.json();
  
  presences.forEach(p => {
    console.log(`${p.seance_titre}: ${p.status}`);
  });
}
```

### Charger stats détaillées
```javascript
async function loadEleveStats(inscriptionId) {
  const response = await fetch(`/api/formateur/api/eleves/${inscriptionId}/stats`);
  const stats = await response.json();
  
  console.log(`Taux présence: ${stats.taux_presence}%`);
  console.log(`Niveaux validés: ${stats.niveaux_valides}/4`);
}
```

---

## Erreurs Gérées

| Code | Message | Cause |
|------|---------|-------|
| 200 | OK | Succès |
| 404 | Inscription non trouvée | ID invalide |
| 422 | Unprocessable Entity | Données invalides |
| 500 | Internal Server Error | Erreur serveur |

---

## Performance & Optimisations

- Index sur `inscription_id` dans presences
- Jointures optimisées avec `select_from`
- Limite de 100 résultats par défaut pour historique
- Cache des niveaux (4 max)
- Calculs agrégés en DB

---

## Version

**Backend Version:** 1.0  
**Date:** Février 2024  
**Status:** Production Ready  

---

**Auteur:** ASTBA Team  
**Dernier update:** 2024-02-07
