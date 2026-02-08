# 🧪 GUIDE DE TEST - Accessibilité WCAG 2.1 AA

## 📋 TEST PLAN

### Phase 1: Validation Automatique (5 min)

#### Outils recommandés:

1. **axe DevTools** (Chrome/Firefox)
   - Installation: https://www.deque.com/axe/devtools/
   - Usage: Clic droit → axe DevTools → Scan
   - Attendre 0 erreur

2. **Lighthouse** (Chrome built-in)
   - F12 → Lighthouse → Accessibility
   - Cible: 90+ score

3. **WAVE** (WebAIM)
   - Installation: https://wave.webaim.org/
   - Usage: Clic droit → WAVE
   - Attendre 0 erreur d'accessibilité

---

### Phase 2: Navigation Clavier (10 min)

**À tester sur chaque page:**

#### 1️⃣ Tab Navigation
```
1. Recharger page
2. Appuyer Tab (ne pas utiliser souris)
3. Vérifier ordre logique:
   - Haut vers bas
   - Gauche vers droite
   - Pas d'éléments sautés
4. Focus doit être VISIBLE (outline bleu 3px)
```

**Checklist:**
- [ ] Focus visible sur tous les boutons
- [ ] Focus visible sur tous les inputs
- [ ] Ordre logique
- [ ] Pas de focus invisible

#### 2️⃣ Shift+Tab (Navigation inverse)
```
1. Appuyer Shift+Tab
2. Revenir en arrière logiquement
```

- [ ] Ordre inverse correct

#### 3️⃣ Enter - Activation bouton
```
1. Focus sur bouton
2. Appuyer Enter
3. Action doit s'exécuter
```

- [ ] Submit buttons: soumettent forme
- [ ] Action buttons: exécutent action
- [ ] Modal buttons: ferment modal

#### 4️⃣ Space - Checkbox/Radio
```
1. Focus sur checkbox
2. Appuyer Space
3. Doit basculer
```

- [ ] Checkboxes: basculent
- [ ] Radio buttons: sélectionnent
- [ ] Buttons: activent (alternative à Enter)

#### 5️⃣ Escape - Fermer modals
```
1. Ouvrir modal (clavier si possible)
2. Appuyer Escape
3. Modal ferme, focus revient au déclencheur
```

- [ ] Modals ferment
- [ ] Focus gère correctement

#### 6️⃣ Arrow Keys - Navigation listes
```
1. Focus sur liste/menu
2. Appuyer ↓ ↑ ← →
3. Naviguer dans items
```

- [ ] Dropdowns: ↓ ↑ naviguent
- [ ] Menu: ← → naviguent
- [ ] Tabs: ← → changent tabs

---

### Phase 3: Test Daltonisme (15 min)

#### Outils:

**Online Simulator:** https://www.color-blindness.com/coblis-color-blindness-simulator/

**Instructions:**
1. Ouvrir page dans navigateur
2. Aller sur Coblis
3. Uploader screenshot ou utiliser live view
4. Tester les 3 types:

#### 1️⃣ Protanopia (Red-Green Blindness)
```
✓ Vérifier: Présent (vert checkmark) reste distingué
✓ Vérifier: Absent (rouge X) reste distingué
✓ Vérifier: Alerte erreur reste lisible
✓ Vérifier: Boutons secondaires restent visibles
```

- [ ] Status badges restent distincts
- [ ] Alertes restent lisibles
- [ ] Boutons restent visibles

#### 2️⃣ Deuteranopia (Red-Green type 2)
```
✓ Même vérifications que Protanopia
✓ Mais avec couleur différente
```

- [ ] Status badges restent distincts
- [ ] Alertes restent lisibles

#### 3️⃣ Tritanopia (Blue-Yellow Blindness)
```
✓ Vérifier: Bouton primaire (bleu) reste visible
✓ Vérifier: Bouton secondaire (orange) reste visible
✓ Vérifier: Info alert (bleu) reste lisible
✓ Vérifier: Warning alert (orange) reste lisible
```

- [ ] Boutons restent distingués
- [ ] Alertes restent lisibles

---

### Phase 4: Test Contraste (10 min)

#### Outil: WebAIM Contrast Checker
https://webaim.org/resources/contrastchecker/

**À vérifier:**

```
1. Texte principal sur fond blanc
   Attendre: 7:1 (AAA)
   
2. Petit texte (< 18px)
   Attendre: 4.5:1 (AA minimum)
   
3. Badges/alertes
   Attendre: 7:1+
   
4. Hover states
   Attendre: toujours lisible
```

**Checklist pour chaque composant:**

| Composant | Fg | Bg | Ratio | Cible | ✓ |
|---|---|---|---|---|---|
| Body text | | | | 7:1 | [ ] |
| H1 | | | | 7:1 | [ ] |
| Button primary | | | | 4.5:1 | [ ] |
| Button secondary | | | | 4.5:1 | [ ] |
| Badge success | | | | 7:1 | [ ] |
| Badge error | | | | 7:1 | [ ] |
| Alert success | | | | 7:1 | [ ] |
| Alert error | | | | 7:1 | [ ] |
| Link visited | | | | 4.5:1 | [ ] |
| Table hover | | | | 4.5:1 | [ ] |

---

### Phase 5: Test Lecteur d'Écran (20 min)

#### Outil: NVDA (gratuit)
Installation: https://www.nvaccess.org/

**Configuration rapide:**
```
1. Télécharger NVDA
2. Installer et lancer
3. Ouvrir navigateur
4. CTRL+Start = activer NVDA
5. CTRL+H = commandes d'aide
```

**À tester:**

#### 1️⃣ Structure sémantique
```
NVDA doit annoncer:
- "Heading 1: [titre]" pour H1
- "Heading 2: [titre]" pour H2
- Navigation pour <nav>
- Main pour <main>
- Footer pour <footer>
```

- [ ] H1-H6 annoncés correctement
- [ ] Landmarks (nav, main, footer) détectés
- [ ] Pas d'heading manqué

#### 2️⃣ Boutons
```
Naviguer avec Tab, NVDA doit dire:
"Button: [label]"
```

- [ ] Tous les boutons annoncés
- [ ] Labels clairs

#### 3️⃣ Formulaires
```
Focus sur input, NVDA dit:
"Edit box: [label]" 
```

- [ ] Labels associés
- [ ] Champs requis marqués (*)
- [ ] Messages d'erreur annoncés

#### 4️⃣ Tableaux
```
NVDA doit annoncer:
- Headers (TH)
- Row/column number
- Cell content
```

- [ ] Headers annoncés
- [ ] Scope="col" respecté
- [ ] Navigation par flèches OK

#### 5️⃣ Alertes
```
NVDA doit annoncer avec role="alert":
"Alert: [message]"
```

- [ ] Alerts annoncées automatiquement
- [ ] Icons lisibles (✓ ✕ ⚠ ℹ)
- [ ] Message clair

#### 6️⃣ Listes
```
NVDA annonce:
"List with 3 items"
"List item 1 of 3: [content]"
```

- [ ] Listes structurées
- [ ] Nombre d'items annoncé
- [ ] Contenu clair

---

### Phase 6: Test Mobile/Touch (10 min)

**Sur mobile (iOS/Android):**

#### 1️⃣ Touch targets
```
Tous les éléments cliquables doivent avoir:
- Hauteur: 44px minimum
- Largeur: 44px minimum
- Espacement: 8px entre éléments
```

- [ ] Boutons suffisamment grands
- [ ] Inputs hauteur 44px
- [ ] Spacing entre éléments

#### 2️⃣ Responsive
```
Sur 320px, 375px, 480px:
- Pas d'horizontal scroll
- Texte lisible (pas zoom requis)
- Buttons reformatés à 100% width
```

- [ ] Pas de scroll horizontal
- [ ] Texte lisible
- [ ] Buttons accessibles

#### 3️⃣ Zoom
```
User peut zoomer:
- Pinch to zoom OK
- Double-tap to zoom OK
- Pas viewport viewport with user-scalable=no
```

- [ ] Zoom fonctionne
- [ ] Pas de blocage

---

### Phase 7: Test Formulaires (15 min)

#### 1️⃣ Labels
```
Tous les inputs doivent avoir:
- <label for="id">
- ID matchant
- Visible visuellement
```

- [ ] Tous les inputs ont labels
- [ ] Labels visibles
- [ ] For/ID correct

#### 2️⃣ Validation
```
Erreurs doivent:
- Avoir couleur + icon + texte
- Pas couleur seule
- Message explicite
```

- [ ] Messages d'erreur clairs
- [ ] Icônes présentes
- [ ] Plus qu'une couleur

#### 3️⃣ Requiredfields
```
Champs requis doivent:
- Avoir aria-required="true"
- Afficher * visuellement
- Message requis clair
```

- [ ] Marqués * visuellement
- [ ] aria-required présent
- [ ] Message d'erreur clair

#### 4️⃣ Hints
```
Texte d'aide:
- aria-describedby pointant vers id
- Texte doux (gris)
- Pas requis pour comprendre
```

- [ ] Hints présents si complexe
- [ ] Styling léger (doux)
- [ ] aria-describedby si besoin

---

### Phase 8: Presence/Attendance (10 min)

**Cas critique - WCAG color-blind:**

```html
<!-- Structure testé -->
<td>
    <span class="status status-present">
        Présent
    </span>
</td>
```

#### À vérifier:

1. **Couleur seule?** ❌
   - [ ] Checkmark (✓) présent
   - [ ] Border gauche présent
   - [ ] Texte "Présent" présent

2. **Absent visible?** ❌
   - [ ] X (✕) présent
   - [ ] Border rouge présent
   - [ ] Texte "Absent" présent

3. **Daltonien voit la différence?** ✓
   - [ ] Protanopia: OUI (border + icon)
   - [ ] Deuteranopia: OUI (border + icon)
   - [ ] Tritanopia: OUI (border + icon)

4. **Clavier accessible?**
   - [ ] Tab sur row
   - [ ] Focus visible
   - [ ] Pas juste couleur

---

## 📊 SCORECARD

Imprimer et cocher:

```
KEYBOARD NAVIGATION
- [ ] Tab order logique (Haut→Bas, Gauche→Droite)
- [ ] Focus visible 3px
- [ ] Boutons activés Enter
- [ ] Checkboxes basculent Space
- [ ] Modals ferment Escape
- [ ] Skip-link visible

DALTONISME (Color-Blind Safe)
- [ ] Protanopia: ✓ (pas confusion)
- [ ] Deuteranopia: ✓ (pas confusion)
- [ ] Tritanopia: ✓ (pas confusion)
- [ ] Status badges: icône + border + texte
- [ ] Alertes: icône + border + texte
- [ ] Pas info couleur-seule

CONTRASTE (WCAG 2.1 AA)
- [ ] Body text: 7:1+
- [ ] Headings: 7:1+
- [ ] Buttons: 4.5:1+
- [ ] Badges: 7:1+
- [ ] Alerts: 7:1+

LECTEUR D'ÉCRAN (NVDA)
- [ ] H1-H6 hiérarchie OK
- [ ] Landmarks (nav, main, footer) présents
- [ ] Buttons annoncés
- [ ] Form labels associés
- [ ] Table headers scope="col"
- [ ] Alerts role="alert"

MOBILE (Touch)
- [ ] Boutons 44×44px minimum
- [ ] Inputs 44px hauteur
- [ ] Pas horizontal scroll
- [ ] Texte lisible
- [ ] Zoom fonctionnel

FORMULAIRES (WCAG)
- [ ] Labels for="id"
- [ ] Champs requis *
- [ ] Messages d'erreur explicites
- [ ] Focus visible
- [ ] Validation feedback clair

PRÉSENCE/ATTENDANCE (CRITICAL)
- [ ] Présent: ✓ + vert + border
- [ ] Absent: ✕ + rouge + border
- [ ] Retard: ⏱ + orange + border
- [ ] Excusé: ℹ + bleu + border

SCORE FINAL
- [ ] 0 erreurs axe DevTools
- [ ] 90+ Lighthouse Accessibility
- [ ] Keyboard navigation 100%
- [ ] Color-blind safe 100%
- [ ] Lecteur écran 100%

RÉSULTAT: ✅ WCAG 2.1 AA COMPLIANT
```

---

## 🔗 RESSOURCES WCAG

### Documentation
- https://www.w3.org/WAI/WCAG21/quickref/ - Quick ref
- https://www.w3.org/WAI/test-evaluate/ - Test methods

### Outils
- https://wave.webaim.org/ - WAVE
- https://www.deque.com/axe/devtools/ - axe DevTools
- https://webaim.org/resources/contrastchecker/ - Contrast
- https://www.color-blindness.com/coblis-color-blindness-simulator/ - Color-blind sim
- https://www.nvaccess.org/ - NVDA

### Ressources ASTBA
- `/DESIGN_SYSTEM.md` - Spécifications
- `/IMPLEMENTATION_GUIDE.md` - Guide développeur
- `/WCAG_CHECKLIST.md` - Checklist complète
- `/ACCESSIBILITY_REFACTOR_REPORT.md` - Changements apportés

---

**Dernière mise à jour:** Février 2026  
**Standard:** WCAG 2.1 Level AA  
**Durée test estimée:** 60-90 minutes