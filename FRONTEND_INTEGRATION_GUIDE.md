# Guide d'Intégration Frontend

## Pour connecter `eleve.html` avec le backend

### 1. Charger la liste des élèves (UC-F2)

#### HTML
```html
<!-- Dans eleve.html -->
<div id="eleves-list">
  <!-- Le contenu sera généré par JS -->
</div>

<script src="/static/js/eleves.js"></script>
```

#### JavaScript (`/static/js/eleves.js`)
```javascript
// Charger liste élèves au chargement de la page
document.addEventListener('DOMContentLoaded', async () => {
  const eleves = await loadElevesList();
  displayElevesList(eleves);
});

async function loadElevesList() {
  try {
    const response = await fetch('/api/formateur/api/eleves');
    if (!response.ok) throw new Error('Erreur chargement élèves');
    return await response.json();
  } catch (error) {
    console.error('Error loading eleves:', error);
    return [];
  }
}

function displayElevesList(eleves) {
  const listDiv = document.getElementById('eleves-list');
  
  eleves.forEach(eleve => {
    const card = document.createElement('div');
    card.className = 'eleve-card';
    card.innerHTML = `
      <h3>${eleve.eleve_prenom} ${eleve.eleve_nom}</h3>
      <p>Matricule: ${eleve.matricule}</p>
      <p>Niveau: ${eleve.niveau_actuel}</p>
      <p>Niveaux validés: ${eleve.niveaux_valides}/4</p>
      <p>Présence: ${eleve.taux_presence_global.toFixed(1)}%</p>
      <button onclick="viewEleveFiche(${eleve.inscription_id})">
        Voir fiche détaillée
      </button>
    `;
    listDiv.appendChild(card);
  });
}
```

---

### 2. Afficher la fiche élève (UC-F3)

#### JavaScript
```javascript
async function viewEleveFiche(inscriptionId) {
  try {
    const fiche = await fetch(
      `/api/formateur/api/eleves/${inscriptionId}`
    ).then(r => r.json());
    
    displayEleveFiche(fiche);
  } catch (error) {
    console.error('Error loading fiche:', error);
  }
}

function displayEleveFiche(fiche) {
  // Header
  document.getElementById('eleve-name').textContent = 
    `${fiche.eleve_prenom} ${fiche.eleve_nom}`;
  
  document.getElementById('eleve-email').textContent = fiche.email;
  document.getElementById('eleve-matricule').textContent = fiche.matricule;
  document.getElementById('formation-title').textContent = fiche.formation_titre;
  
  // Progression par niveau
  const niveauxDiv = document.getElementById('niveaux-progress');
  niveauxDiv.innerHTML = '';
  
  fiche.niveaux_progress.forEach(niveau => {
    const bar = document.createElement('div');
    bar.className = 'niveau-progress-bar';
    bar.innerHTML = `
      <div>
        <h4>${niveau.niveau_nom}</h4>
        <p>${niveau.seances_presentes}/${niveau.total_seances} séances</p>
        <div class="progress-bar">
          <div class="progress-fill" 
               style="width: ${niveau.taux_completion}%">
            ${niveau.taux_completion.toFixed(1)}%
          </div>
        </div>
        <p>${niveau.est_valide ? '✓ Validé' : '⏳ En cours'}</p>
      </div>
    `;
    niveauxDiv.appendChild(bar);
  });
  
  // Progression globale
  const globalProgress = fiche.progress_global;
  document.getElementById('global-progress').innerHTML = `
    <h3>Progression globale</h3>
    <p>${globalProgress.niveaux_valides}/4 niveaux</p>
    <p>Complètement à ${globalProgress.taux_global_completion.toFixed(1)}%</p>
    ${globalProgress.formation_complete ? 
      `<p>✓ FORMATION COMPLÉTÉE</p>
       <p>Certificat: ${fiche.certificat_numero}</p>` : ''}
  `;
  
  // Afficher modal
  document.getElementById('fiche-modal').style.display = 'block';
}
```

---

### 3. Afficher l'avancement par niveau (UC-F9)

#### JavaScript
```javascript
async function loadNiveauDetails(inscriptionId) {
  try {
    const niveaux = await fetch(
      `/api/formateur/api/eleves/${inscriptionId}/niveaux`
    ).then(r => r.json());
    
    displayNiveauDetails(niveaux);
  } catch (error) {
    console.error('Error loading niveaux:', error);
  }
}

function displayNiveauDetails(niveaux) {
  const container = document.getElementById('niveaux-details');
  
  niveaux.forEach(niveau => {
    const progressPercent = (niveau.seances_presentes / niveau.total_seances) * 100;
    
    const html = `
      <div class="niveau-detail">
        <h3>${niveau.niveau_nom}</h3>
        <div class="progress-indicator">
          <span class="seances-count">
            ${niveau.seances_presentes}/${niveau.total_seances}
          </span>
          <div class="progress-bar">
            <div class="progress-fill" style="width: ${progressPercent}%"></div>
          </div>
          <span class="percentage">${progressPercent.toFixed(1)}%</span>
        </div>
        <p class="validation-status">
          ${niveau.est_valide ? 
            '✓ Niveau validé' : 
            `⏳ En cours (manque ${niveau.total_seances - niveau.seances_presentes} séance(s))`}
        </p>
      </div>
    `;
    
    container.insertAdjacentHTML('beforeend', html);
  });
}
```

---

### 4. Afficher l'historique des présences (UC-F10)

#### JavaScript
```javascript
async function loadPresenceHistory(inscriptionId) {
  try {
    const response = await fetch(
      `/api/formateur/api/eleves/${inscriptionId}/presences?limit=50`
    );
    const presences = await response.json();
    
    displayPresenceHistory(presences);
  } catch (error) {
    console.error('Error loading history:', error);
  }
}

function displayPresenceHistory(presences) {
  const tableBody = document.getElementById('presence-history-body');
  tableBody.innerHTML = '';
  
  presences.forEach(p => {
    const row = document.createElement('tr');
    
    // Déterminer la couleur/icône
    let statusClass = '';
    let statusText = '';
    
    if (p.status === 'present') {
      statusClass = 'status-present';
      statusText = '✓ Présent';
    } else if (p.status === 'justified_absent') {
      statusClass = 'status-justified';
      statusText = 'ⓘ Absence justifiée';
    } else if (p.status === 'makeup') {
      statusClass = 'status-makeup';
      statusText = '↻ Rattrapage';
    } else {
      statusClass = 'status-absent';
      statusText = '✗ Absent';
    }
    
    row.innerHTML = `
      <td>${p.seance_titre}</td>
      <td>${p.seance_date || 'N/A'}</td>
      <td>${p.niveau_nom}</td>
      <td>
        <span class="status-badge ${statusClass}">
          ${statusText}
        </span>
      </td>
      <td>${p.rattrapage ? `Rattrapage: ${p.rattrapage_date}` : '-'}</td>
      <td>${p.notes || '-'}</td>
    `;
    
    tableBody.appendChild(row);
  });
}
```

---

### 5. CSS pour les composants

#### `/static/css/eleves.css`
```css
/* Liste élèves */
#eleves-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 20px;
  padding: 20px;
}

.eleve-card {
  background: white;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  cursor: pointer;
  transition: all 0.3s;
}

.eleve-card:hover {
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  transform: translateY(-2px);
}

/* Progress bar */
.progress-bar {
  width: 100%;
  height: 8px;
  background: #e0e0e0;
  border-radius: 4px;
  overflow: hidden;
  margin: 8px 0;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #10B981, #34d399);
  transition: width 0.3s;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 10px;
}

/* Statuts */
.status-badge {
  display: inline-block;
  padding: 4px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 600;
}

.status-present {
  background: #d1fae5;
  color: #065f46;
}

.status-absent {
  background: #fee2e2;
  color: #7f1d1d;
}

.status-justified {
  background: #fef3c7;
  color: #92400e;
}

.status-makeup {
  background: #dbeafe;
  color: #0c2340;
}

/* Modal */
.fiche-modal {
  display: none;
  position: fixed;
  z-index: 1000;
  left: 0;
  top: 0;
  width: 100%;
  height: 100%;
  background: rgba(0,0,0,0.5);
}

.modal-content {
  background: white;
  margin: 50px auto;
  padding: 30px;
  border: 1px solid #ccc;
  border-radius: 8px;
  width: 90%;
  max-width: 800px;
  max-height: 90vh;
  overflow-y: auto;
}

/* Historique */
#presence-history-body tr:hover {
  background: #f5f5f5;
}

#presence-history-body td {
  padding: 12px;
  border-bottom: 1px solid #e0e0e0;
}
```

---

### 6. HTML Minimal

```html
<!-- Partie liste -->
<div id="eleves-list"></div>

<!-- Partie fiche détaillée -->
<div id="fiche-modal" class="fiche-modal">
  <div class="modal-content">
    <span class="close" onclick="closeFiche()">&times;</span>
    
    <h2 id="eleve-name"></h2>
    <p id="eleve-email"></p>
    <p id="eleve-matricule"></p>
    <p id="formation-title"></p>
    
    <div id="niveaux-progress"></div>
    <div id="global-progress"></div>
    
    <!-- Historique présences -->
    <h3>Historique des présences</h3>
    <table>
      <thead>
        <tr>
          <th>Séance</th>
          <th>Date</th>
          <th>Niveau</th>
          <th>Statut</th>
          <th>Rattrapage</th>
          <th>Notes</th>
        </tr>
      </thead>
      <tbody id="presence-history-body"></tbody>
    </table>
  </div>
</div>

<script src="/static/js/eleves.js"></script>
```

---

### 7. Flux Utilisateur Complet

```
1. Page charge → loadElevesList()
   ↓
2. Affiche liste élèves avec stats
   ↓
3. Utilisateur clique "Voir fiche détaillée"
   ↓
4. viewEleveFiche(id) → loadEleveFiche(id)
   ↓
5. Affiche fiche complète
   - Info personnelle
   - Progression par niveau
   - Historique présences
   ↓
6. Utilisateur peut consulter historique complet
```

---

### 8. Erreurs à Gérer

```javascript
async function loadElevesList() {
  try {
    const response = await fetch('/api/formateur/api/eleves');
    
    if (response.status === 404) {
      console.error('Endpoint non trouvé');
      return [];
    }
    
    if (response.status === 500) {
      console.error('Erreur serveur');
      return [];
    }
    
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }
    
    return await response.json();
  } catch (error) {
    console.error('Error:', error);
    showErrorMessage('Impossible de charger les élèves');
    return [];
  }
}
```

---

### 9. Optimisations

```javascript
// Cache les résultats
const eleveCache = new Map();

async function loadElevesList(useCache = true) {
  const cacheKey = 'eleves-list';
  
  if (useCache && eleveCache.has(cacheKey)) {
    return eleveCache.get(cacheKey);
  }
  
  const data = await fetch('/api/formateur/api/eleves').then(r => r.json());
  eleveCache.set(cacheKey, data);
  
  // Invalider cache après 5 min
  setTimeout(() => eleveCache.delete(cacheKey), 5 * 60 * 1000);
  
  return data;
}

// Pagination pour historique long
async function loadPresenceHistoryPaginated(inscriptionId, page = 1) {
  const limit = 20;
  const offset = (page - 1) * limit;
  
  return await fetch(
    `/api/formateur/api/eleves/${inscriptionId}/presences?limit=${limit}`
  ).then(r => r.json());
}
```

---

### 10. Exemple Complet Intégré

```html
<!DOCTYPE html>
<html>
<head>
  <title>Élèves - ASTBA</title>
  <link rel="stylesheet" href="/static/css/style.css">
  <link rel="stylesheet" href="/static/css/eleves.css">
</head>
<body>
  <div class="container">
    <h1>Gestion des Élèves</h1>
    
    <!-- Filtre -->
    <div class="filter-bar">
      <input type="text" id="search" placeholder="Chercher un élève...">
    </div>
    
    <!-- Liste -->
    <div id="eleves-list"></div>
    
    <!-- Fiche modale -->
    <div id="fiche-modal" class="fiche-modal">
      <div class="modal-content">
        <span class="close" onclick="closeFiche()">&times;</span>
        <div id="fiche-content"></div>
      </div>
    </div>
  </div>
  
  <script src="/static/js/eleves.js"></script>
</body>
</html>
```

---

**Prêt pour intégration! 🚀**

Tous les endpoints sont disponibles et documentés.

Frontend peut directement appeler les URLs `/api/formateur/api/eleves/*`
