# 📐 GUIDE D'IMPLÉMENTATION - DESIGN SYSTEM ASTBA

## Vue d'ensemble

Ce guide explique comment utiliser le design system accessible WCAG 2.1 AA d'ASTBA dans vos templates et styles.

---

## 📦 Structure des fichiers CSS

```
/app/static/css/
├── design-system.css              ← Variables CSS (import en premier!)
├── components-accessible.css      ← Composants accessibles
├── structure.css                  ← Styles généraux
├── admin/
│   ├── common.css                 ← Layout/sidebar admin
│   ├── dashboard.css              ← Admin dashboard
│   ├── eleves.css
│   ├── formateurs.css
│   ├── certificats.css
│   └── historique.css
├── responsable/
│   ├── common.css                 ← Layout/sidebar responsable
│   ├── dashboard.css
│   ├── formations.css
│   ├── affectations.css
│   └── suivi.css
└── formateur/
    ├── common.css
    ├── dashboard.css
    ├── presence.css
    ├── formations.js
    └── eleve.css
```

---

## 🎨 Ordre d'importation des CSS dans les templates

**OBLIGATOIRE** - Respecter cet ordre pour éviter les conflits:

```html
<!-- 1. Design System (Variables CSS) -->
<link rel="stylesheet" href="/static/css/design-system.css">

<!-- 2. Composants réutilisables -->
<link rel="stylesheet" href="/static/css/components-accessible.css">

<!-- 3. Structure générale -->
<link rel="stylesheet" href="/static/css/structure.css">

<!-- 4. Module commun (layout, sidebar) -->
<link rel="stylesheet" href="/static/css/admin/common.css">

<!-- 5. Page spécifique -->
<link rel="stylesheet" href="/static/css/admin/dashboard.css">

<!-- Polices -->
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
```

---

## 🔧 Utilisation des variables CSS

### Couleurs

```css
/* Utiliser les variables, JAMAIS les hex directes */

/* ✅ BON */
.button {
    background-color: var(--color-primary-dark);
    color: var(--color-bg-white);
}

/* ❌ MAUVAIS */
.button {
    background-color: #1E3A8A;
    color: #FFFFFF;
}
```

### Tous les contextes

```css
/* Textes */
color: var(--color-text-primary);       /* H1, texte fort */
color: var(--color-text-normal);        /* Texte body */
color: var(--color-text-soft);          /* Secondaire */

/* Backgrounds */
background-color: var(--color-bg-white);
background-color: var(--color-bg-primary);

/* Bordures */
border-color: var(--color-border-normal);

/* Sémantiques */
color: var(--color-success);            /* Succès */
color: var(--color-error);              /* Erreur */
color: var(--color-warning);            /* Attention */
color: var(--color-info);               /* Information */

/* Typographie */
font-size: var(--font-size-body);       /* 16px */
font-size: var(--font-size-small);      /* 14px */
font-weight: var(--font-weight-semibold);
line-height: var(--line-height-normal); /* 1.5 */

/* Espacements */
padding: var(--spacing-md);             /* 16px */
margin: var(--spacing-lg);              /* 24px */
gap: var(--spacing-sm);                 /* 8px */

/* Transitions */
transition: var(--transition);          /* 150ms ease */

/* Ombres */
box-shadow: var(--shadow-md);
```

---

## 🎯 Composants Accessibles

### Boutons

```html
<!-- Bouton primaire (CTA) -->
<button class="btn btn-primary">
    Créer
</button>

<!-- Bouton succès -->
<button class="btn btn-success">
    Valider
</button>

<!-- Bouton danger (suppression) -->
<button class="btn btn-danger" onclick="confirmDelete()">
    Supprimer
</button>

<!-- Bouton secondaire (outline) -->
<button class="btn btn-secondary">
    Annuler
</button>

<!-- Bouton désactivé -->
<button class="btn btn-primary" disabled>
    Indisponible
</button>

<!-- Bouton petit -->
<button class="btn btn-primary btn-sm">
    Compact
</button>
```

**Focus automatiquement visible** ✓  
**Dimensions 44×44px minimum** ✓  
**États hover/active visibles** ✓

### Formulaires

```html
<form>
    <!-- Groupe formulaire -->
    <div class="form-group">
        <!-- Label obligatoire avec ID -->
        <label for="email">Adresse email</label>
        
        <!-- Input avec aria-describedby -->
        <input 
            type="email" 
            id="email" 
            name="email"
            aria-describedby="email-hint email-error"
            required>
        
        <!-- Texte d'aide -->
        <span id="email-hint" class="form-hint">
            Format: nom@exemple.com
        </span>
        
        <!-- Message d'erreur (caché par défaut) -->
        <span id="email-error" class="form-error" style="display: none;" role="alert">
            Veuillez entrer une adresse email valide
        </span>
    </div>
    
    <!-- Inputs minimalistes -->
    <div class="form-group">
        <label for="password">Mot de passe</label>
        <input type="password" id="password" required>
    </div>
    
    <!-- Select -->
    <div class="form-group">
        <label for="role">Rôle</label>
        <select id="role" required>
            <option value="">Sélectionner un rôle</option>
            <option value="formateur">Formateur</option>
            <option value="admin">Administrateur</option>
        </select>
    </div>
    
    <button type="submit" class="btn btn-primary">
        Envoyer
    </button>
</form>
```

**Hauteur input: 44px (WCAG)** ✓  
**Police: 16px (prévient zoom)** ✓  
**Labels obligatoires** ✓  
**Focus visible** ✓

### Alertes

```html
<!-- Succès -->
<div class="alert alert-success" role="alert">
    ✓ Les données ont été sauvegardées
</div>

<!-- Erreur -->
<div class="alert alert-error" role="alert">
    ✕ Erreur: Veuillez vérifier le formulaire
</div>

<!-- Attention -->
<div class="alert alert-warning" role="alert">
    ⚠ Attention: Cette action est irréversible
</div>

<!-- Information -->
<div class="alert alert-info">
    ℹ Pour plus d'informations, consultez l'aide
</div>
```

**Contrastes 7:1+** ✓  
**Couleur + icône + texte** ✓  
**Accessible aux lecteurs d'écran** ✓

### Cartes

```html
<div class="card">
    <!-- En-tête optionnel -->
    <div class="card-header">
        <h2 class="card-title">Titre de la carte</h2>
    </div>
    
    <!-- Contenu principal -->
    <div class="card-body">
        <p>Contenu de la carte...</p>
    </div>
    
    <!-- Pied de page optionnel -->
    <div class="card-footer">
        <button class="btn btn-sm btn-secondary">Annuler</button>
        <button class="btn btn-sm btn-primary">Valider</button>
    </div>
</div>
```

### Badges

```html
<!-- Statuts -->
<span class="badge badge-success">Actif</span>
<span class="badge badge-error">Inactif</span>
<span class="badge badge-warning">En attente</span>
<span class="badge badge-info">Nouveau</span>
<span class="badge badge-primary">Défaut</span>
```

### Tableaux

```html
<table>
    <!-- En-tête obligatoire -->
    <thead>
        <tr>
            <th>Nom</th>
            <th>Email</th>
            <th>Statut</th>
            <th>Actions</th>
        </tr>
    </thead>
    
    <!-- Corps du tableau -->
    <tbody>
        <tr>
            <td>Jean Dupont</td>
            <td>jean@example.com</td>
            <td><span class="badge badge-success">Actif</span></td>
            <td>
                <button class="btn btn-sm btn-secondary">Éditer</button>
            </td>
        </tr>
    </tbody>
</table>
```

**Thead/Tbody structurés** ✓  
**Lignes cliquables accessibles** ✓  
**Contraste 7:1** ✓

---

## ♿ Accessibilité: Checklist obligatoire

### Pour chaque composant:

- [ ] **Focus visible** - Outline 3px visible au clavier
- [ ] **Tailles minimum** - Boutons 44×44px, inputs 44px
- [ ] **Contraste** - 7:1 pour texte principal, 4.5:1 pour petit texte
- [ ] **Labels** - Tout input a un `<label for="id">`
- [ ] **ARIA** - `aria-describedby`, `role="alert"`, etc.
- [ ] **Couleur** - Info JAMAIS par couleur seule
- [ ] **Navigation clavier** - Tab order logique
- [ ] **Texte significatif** - Pas juste des icônes

### Validation WCAG 2.1 AA

```bash
# Outils recommandés:
1. axe DevTools (Chrome extension)
2. WebAIM Contrast Checker
3. NVDA (lecteur d'écran gratuit)
4. Keyboard navigation (Tab + Arrow keys)
```

---

## 🚨 Erreurs communes à éviter

### ❌ MAUVAIS

```css
/* 1. Couleurs héx directes au lieu de variables */
button { background: #1E3A8A; }

/* 2. Contraste insuffisant */
color: #999999;          /* Contraste: 4.1:1 - FAIL */

/* 3. Taille texte trop petite */
font-size: 12px;         /* FAIL pour contenu principal */

/* 4. Input sans label */
<input type="email">     /* FAIL - no label */

/* 5. Bouton sans focus visible */
button { outline: none; } /* FAIL - no focus */

/* 6. Information par couleur seule */
<div style="color: red;">Erreur</div>  /* FAIL */
```

### ✅ BON

```css
/* 1. Utiliser variables */
button { background: var(--color-primary-dark); }

/* 2. Contraste validé */
color: var(--color-text-normal);  /* 13:1 ✓ */

/* 3. Taille minimale */
font-size: var(--font-size-body); /* 16px ✓ */

/* 4. Label avec for/id */
<label for="email">Email</label>
<input type="email" id="email">

/* 5. Focus visible */
button:focus-visible {
    outline: 3px solid var(--color-primary-darkest);
}

/* 6. Couleur + texte + icône */
<div class="alert alert-error" role="alert">
    ✕ Erreur: Champ obligatoire
</div>
```

---

## 📝 Exemples complets

### Formulaire accessible complet

```html
<form class="form-container">
    <h1>Inscription</h1>
    
    <div class="form-group">
        <label for="nom">Nom complet *</label>
        <input 
            type="text" 
            id="nom" 
            name="nom"
            required
            aria-required="true">
    </div>
    
    <div class="form-group">
        <label for="email">Email *</label>
        <input 
            type="email" 
            id="email" 
            name="email"
            required
            aria-required="true"
            aria-describedby="email-hint">
        <span id="email-hint" class="form-hint">
            Ex: nom@organisation.fr
        </span>
    </div>
    
    <div class="form-group">
        <label for="role">Rôle *</label>
        <select id="role" required>
            <option value="">- Sélectionner -</option>
            <option value="formateur">Formateur</option>
            <option value="responsable">Responsable</option>
            <option value="admin">Administrateur</option>
        </select>
    </div>
    
    <div class="form-actions" style="display: flex; gap: var(--spacing-md);">
        <button type="submit" class="btn btn-primary">
            S'inscrire
        </button>
        <button type="reset" class="btn btn-secondary">
            Annuler
        </button>
    </div>
</form>
```

### Tableau avec actions

```html
<table>
    <thead>
        <tr>
            <th scope="col">Élève</th>
            <th scope="col">Formation</th>
            <th scope="col">Présence</th>
            <th scope="col">Actions</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Marie Martin</td>
            <td>Python Avancé</td>
            <td><span class="badge badge-success">92%</span></td>
            <td>
                <button class="btn btn-sm btn-secondary" aria-label="Éditer Marie Martin">
                    Éditer
                </button>
                <button class="btn btn-sm btn-danger" aria-label="Supprimer Marie Martin">
                    Supprimer
                </button>
            </td>
        </tr>
    </tbody>
</table>
```

---

## 🔍 Valider votre implémentation

### 1. Contraste des couleurs

```
Visitez: https://webaim.org/resources/contrastchecker/

Copier/coller vos valeurs RGB:
- Texte: #374151 (55, 65, 81)
- Bg: #FFFFFF (255, 255, 255)
- Résultat attendu: 13:1 (WCAG AAA) ✓
```

### 2. Navigation au clavier

```
1. Appuyer sur TAB
2. Le focus doit être visible (outline 3px)
3. Parcourir toute la page
4. Focus order logique (haut→bas, gauche→droite)
5. Pas de focus perdu
```

### 3. Lecteur d'écran

```
Télécharger NVDA (gratuit):
https://www.nvaccess.org/download/

1. F5 - Scanner la page
2. NVDA + Up Arrow - Lire depuis le haut
3. Vérifier les descriptions
4. Tester tous les boutons
```

---

## 📞 Support & Questions

- **Audit WCAG complet**: Consultez `DESIGN_SYSTEM.md`
- **Problème de contraste**: Utilisez https://webaim.org/resources/contrastchecker/
- **Design review**: Créer une PR et demander audit

---

**Dernière mise à jour:** Février 2026  
**Conformité:** WCAG 2.1 Niveau AA  
**Mainteneur:** Design System ASTBA