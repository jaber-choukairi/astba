# 📋 FICHE RAPIDE - ARIA STATES & INCLUSIVITÉ

## Attributs ARIA Visuels (Avec Icônes & Motifs)

### aria-pressed (Toggles/Filtres)
```html
<!-- Inactive -->
<button aria-pressed="false">Filtre</button>
<!-- Affiche: Gris, border dashed, opacity 0.8 -->

<!-- Active -->
<button aria-pressed="true">Filtre ✓</button>
<!-- Affiche: Bleu foncé, border épais, inset shadow, + icône ✓ -->
```

### aria-selected (Listes)
```html
<!-- Non sélectionné -->
<div aria-selected="false" role="option">Option</div>
<!-- Affiche: opacity 0.7, border transparent -->

<!-- Sélectionné -->
<div aria-selected="true" role="option">◆ Option</div>
<!-- Affiche: Fond bleu clair, border bleu, ◆ icône -->
```

### aria-current (Navigation Active)
```html
<a href="/dashboard" aria-current="page">▶ Dashboard</a>
<!-- Affiche: Fond bleu foncé, texte blanc, ▶ icône -->
<a href="/autres">Autres</a>
<!-- Affiche: Normal -->
```

### aria-expanded (Collapsibles)
```html
<!-- Fermé -->
<button aria-expanded="false">▶ Formations (3)</button>

<!-- Ouvert -->
<button aria-expanded="true">▼ Formations (3)</button>
```

### aria-busy (Chargements)
```html
<button aria-busy="false">Enregistrer</button>
<!-- Affiche: Normal -->

<button aria-busy="true">Enregistrer ⟳</button>
<!-- Affiche: Opacity 0.7, animation spin, pointeurs désactivés -->
```

### aria-invalid (Validation)
```html
<!-- Valide -->
<input aria-invalid="false" class="is-valid">
<!-- Affiche: Border verte, icône ✓ à droite -->

<!-- Invalide -->
<input aria-invalid="true" class="is-invalid">
<!-- Affiche: Border rouge, icône ✕ à droite, fond rose clair -->
```

### aria-required (Champs Obligatoires)
```html
<label for="name">Nom <span aria-required="true">*</span></label>
<!-- Affiche: "Nom *" avec * en rouge -->
```

### aria-disabled (Désactivé)
```html
<button aria-disabled="true">Action</button>
<!-- Affiche: Opacity 0.5, cursor not-allowed, pointeurs OFF -->
```

---

## Badges avec Icônes (Never Color-Only)

| Classe | Icône | HTML | Rendu |
|--------|-------|------|-------|
| `.badge-success` | ✓ | `<span class="badge badge-success">✓ Succès</span>` | 🟢 vert + ✓ |
| `.badge-danger` | ✕ | `<span class="badge badge-danger">✕ Erreur</span>` | 🔴 rouge + ✕ |
| `.badge-warning` | ⚠ | `<span class="badge badge-warning">⚠ Attention</span>` | 🟠 orange + ⚠ |
| `.badge-info` | ℹ | `<span class="badge badge-info">ℹ Info</span>` | 🔵 bleu + ℹ |
| `.badge-primary` | ◆ | `<span class="badge badge-primary">◆ Actif</span>` | 🔷 bleu + ◆ |
| `.badge-secondary` | ◯ | `<span class="badge badge-secondary">◯ Neutre</span>` | ⚪ gris + ◯ |

---

## Input Validation (Icônes SVG)

```html
<!-- Valid Input -->
<label for="email">Email</label>
<input id="email" type="email" class="is-valid">
<!-- CSS ajoute: border verte + icône ✓ à droite -->

<!-- Invalid Input -->
<label for="email">Email</label>
<input id="email" type="email" class="is-invalid" aria-invalid="true" aria-describedby="email-error">
<div id="email-error" role="alert" class="form-error">
  ✕ Email invalide
</div>
<!-- CSS ajoute: border rouge + icône ✕ à droite + fond rose -->
```

---

## Progress Bar Visible

```html
<div class="progress" 
     role="progressbar" 
     aria-valuenow="75" 
     aria-valuemin="0" 
     aria-valuemax="100"
     aria-label="Traitement: 75%">
  <div class="progress-bar" style="width: 75%">75%</div>
</div>
<!-- CSS affiche: barre dégradée verte → bleu -->

<!-- Complété (100%) -->
<div class="progress" aria-valuenow="100">
  <div class="progress-bar">✓ Complété</div>
</div>
<!-- CSS affiche: barre verte + ✓ à droite -->
```

---

## Spinner de Chargement

```html
<div class="spinner" role="status" aria-label="Chargement..."></div>
<!-- CSS: border tournante (animation spin) -->
```

---

## Checkboxes & Radios

```html
<!-- Checkbox -->
<div class="checkbox-wrapper">
  <input type="checkbox" id="confirm">
  <label for="confirm">Je confirme</label>
</div>

<!-- Radio Group -->
<fieldset>
  <legend>Statut *</legend>
  <div class="radio-wrapper">
    <input type="radio" id="present" name="status" value="p">
    <label for="present">✓ Présent</label>
  </div>
  <div class="radio-wrapper">
    <input type="radio" id="absent" name="status" value="a">
    <label for="absent">✕ Absent</label>
  </div>
</fieldset>
```

---

## Navigation Actuelle

```html
<nav>
  <a href="/dashboard" aria-current="page">▶ Dashboard</a>
  <!-- ↑ Page active: fond bleu foncé, texte blanc, ▶ icône -->
  
  <a href="/formations">Formations</a>
  <!-- ↑ Page inactif: normal -->
</nav>
```

---

## Tooltips (Texte, jamais couleur seule)

```html
<!-- Avec data-title -->
<span class="tooltip" 
      data-title="Format: JJ/MM/AAAA"
      aria-label="Format attendu: JJ/MM/AAAA">
  📅 Date
</span>

<!-- Avec aria-describedby -->
<span class="tooltip" aria-describedby="date-hint">📅 Date</span>
<div id="date-hint" hidden>Format attendu: JJ/MM/AAAA</div>
```

---

## Filter Tags Avec Fermeture

```html
<div class="tag">
  ■ Classe 3B
  <button class="tag-close" 
          aria-label="Supprimer Classe 3B"
          onclick="removeTag(this)">
    ✕
  </button>
</div>
```

---

## WCAG 2.1 AA - Color-Blind Safe

### ✅ BON
```html
<span style="color: red">✕ Erreur</span>
<!-- Couleur + icône + texte = visible -->

<button aria-pressed="true" class="btn-active">✓ Activé</button>
<!-- Border + couleur + icône + texte = visible -->
```

### ❌ MAUVAIS
```html
<span style="color: red">Erreur</span>
<!-- Couleur seule = invisible pour daltonien -->

<button style="background: red">Action</button>
<!-- Couleur seule = peut être confondue (rouge-vert) -->
```

---

## JavaScript Integration

```javascript
// Annoncer état aria-pressed
function toggleFilter(btn) {
    const isPressed = btn.getAttribute('aria-pressed') === 'true';
    btn.setAttribute('aria-pressed', !isPressed);
    
    // Annoncer au lecteur d'écran
    window.announce.announceUpdate(
        'Filtre',
        isPressed ? 'Désactivé' : 'Activé'
    );
}

// Valider input avec visual + ARIA
function validateEmail(input) {
    const isValid = input.value.includes('@');
    input.setAttribute('aria-invalid', !isValid);
    input.classList.toggle('is-invalid', !isValid);
    input.classList.toggle('is-valid', isValid);
    
    // Annoncer
    if (isValid) {
        window.announce.announceSuccess('Email', 'Valide');
    } else {
        window.announce.announceValidationError('Email', 'Format invalide');
    }
}

// Progress update
function updateProgress(current, total) {
    const progress = document.querySelector('[role="progressbar"]');
    const percent = Math.round((current / total) * 100);
    
    progress.setAttribute('aria-valuenow', percent);
    progress.querySelector('.progress-bar').style.width = percent + '%';
    
    window.announce.announceProgress(current, total, 'Traitement');
}
```

---

## Checklist Daltonisme

### Avant Déploiement
- [ ] Pas de "couleur seule" pour information
- [ ] Icône + texte sur tous les badges
- [ ] Border visible sur tous les states
- [ ] Motif différent (solide/tiret/opacity) pour états
- [ ] Texte explicite ("Présent" vs "Absent")
- [ ] Testé: Viburnum simulator ou color-blindness.com
- [ ] Contraste minimum 4.5:1 (WCAG AA)

### Testing
```
1. Désaturation → https://www.toptal.com/designers/colorfilter
2. Daltonisme → Viburnum Color Blindness Simulator
3. NVDA → Tous states annoncés
4. Clavier → Tab/Shift-Tab/Enter/Space
```

---

## Fichiers CSS Modifiés

- `structure.css`: 
  - Badges avec icônes (✓ ✕ ⚠ ℹ ◆ ◯)
  - Inputs avec SVG icons (✓ et ✕)
  - ARIA states: pressed, selected, current, expanded, busy, invalid, required, disabled
  - Progress bars avec gradient + ✓
  - Spinner animation
  - Checkboxes/radios accent-color
  - Tooltips, tags, etc.

---

**Status: PRODUCTION READY ✅**

Deploy immediately. Test with NVDA. Validate daltonisme.
