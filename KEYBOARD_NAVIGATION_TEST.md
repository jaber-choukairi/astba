# 🎹 Test de Navigation au Clavier - ASTBA

## ✅ Critères de Test

### 1. Navigation Tab/Shift+Tab
- [ ] **Tab**: Naviguer d'élément en élément (gauche à droite, haut en bas)
- [ ] **Shift+Tab**: Naviguer en arrière
- [ ] **Visibilité**: Outline 3px autour de l'élément focalisé
- [ ] **Skip Links**: Premier Tab affiche les skip links en haut-gauche

### 2. Navigation Flèches dans Sidebar
- [ ] **Flèche Bas (↓)**: Descendre dans les éléments du sidebar
- [ ] **Flèche Haut (↑)**: Monter dans les éléments du sidebar
- [ ] **Fléche Droite (→) depuis Sidebar**: Sauter au main content
- [ ] **Focus Visible**: Chaque élément du sidebar affiché clairement au focus
- [ ] **Scroll**: L'élément focalisé scroll en vue si nécessaire

### 3. Navigation Flèches entre Sidebar et Main
- [ ] **Flèche Droite (→) depuis Sidebar**: Navigue vers le premier élément du main content
- [ ] **Flèche Gauche (←) depuis Main**: Navigue vers le dernier/premier élément du sidebar
- [ ] **Smooth Scroll**: La navigation est fluide avec scrollIntoView
- [ ] **Indicateurs**: Flèche "→" affichée au focus dans le sidebar

### 4. Navigation Flèches dans Main Content
- [ ] **Flèche Bas (↓)**: Descendre dans les cartes/lignes du tableau
- [ ] **Flèche Haut (↑)**: Monter dans les cartes/lignes du tableau
- [ ] **Flèche Gauche (←)**: Retourner au sidebar
- [ ] **Flèche Droite (→)**: Naviguer entre colonnes (si applicable)

### 5. Raccourcis Spéciaux
- [ ] **Alt+E**: Aller à "Élèves"
- [ ] **Alt+P**: Aller à "Présence"
- [ ] **Alt+S**: Aller aux "Paramètres"
- [ ] **Alt+M**: Focus au menu (sidebar)
- [ ] **Alt+H**: Focus au header
- [ ] **Alt+?**: Afficher l'aide clavier
- [ ] **Escape**: Fermer la modale (si ouverte)

### 6. Focus Trap dans Modales
- [ ] **Modale Ouverte**: Tab reste dans la modale
- [ ] **Shift+Tab depuis Premier**: Saute au dernier élément
- [ ] **Tab depuis Dernier**: Saute au premier élément
- [ ] **Escape**: Ferme la modale et restaure le focus

### 7. Tableaux & Grilles
- [ ] **Flèche Bas dans Tableau**: Descend de ligne
- [ ] **Flèche Haut dans Tableau**: Monte de ligne
- [ ] **Enter**: Ouvre les détails
- [ ] **Espace**: Coche/décoche la case

### 8. Accessibilité Screen Reader
- [ ] **ARIA Labels**: Tous les éléments ont des aria-label appropriés
- [ ] **Annonces**: Les changements sont annoncés (aria-live)
- [ ] **Descriptions**: Les modales ont aria-labelledby et aria-describedby
- [ ] **Screen Reader**: VoiceOver/JAWS annonce correctement

## 🚀 Étapes de Test

### Test 1: Navigation Simple Tab
1. Ouvrir l'app dans le navigateur
2. Appuyer sur **Tab** pour commencer
3. Vérifier que le premier élément focalisable est mis en relief
4. Continuer à appuyer **Tab** pour parcourir tous les éléments
5. ✅ Tous les éléments interactifs doivent être atteints

### Test 2: Navigation Sidebar → Main
1. Appuyer sur **Tab** jusqu'à être dans le sidebar
2. Appuyer sur **Flèche Bas (↓)** plusieurs fois pour descendre
3. Appuyer sur **Flèche Droite (→)**
4. ✅ Focus devrait se déplacer vers le main content

### Test 3: Navigation Main → Sidebar
1. Appuyer sur **Tab** jusqu'à être dans le main content
2. Appuyer sur **Flèche Gauche (←)**
3. ✅ Focus devrait se déplacer vers le sidebar

### Test 4: Raccourcis Clavier
1. Appuyer sur **Alt+M** (ou Alt+Option+M sur Mac)
2. ✅ Focus devrait aller au menu
3. Appuyer sur **Alt+?**
4. ✅ L'aide clavier devrait s'afficher

### Test 5: Modale
1. Appuyer sur **Tab** jusqu'à un bouton qui ouvre une modale
2. Appuyer sur **Enter** pour ouvrir la modale
3. Appuyer sur **Tab** pour naviguer dans la modale
4. ✅ Focus devrait rester piégé dans la modale
5. Appuyer sur **Escape**
6. ✅ Modale ferme et focus retourne au bouton

## 📋 Checklist de Conformité WCAG 2.1 AA

- [ ] **2.1.1**: Tous les éléments accessibles au clavier
- [ ] **2.1.2**: Navigation au clavier complète (Tab, Flèches, Escape)
- [ ] **2.1.3**: Pas de pièges clavier (sauf modales avec focus trap)
- [ ] **2.4.1**: Skip links disponibles
- [ ] **2.4.3**: Focus visible (outline 3px + contraste)
- [ ] **2.4.7**: Focus indicateur distinctif
- [ ] **3.2.1**: Pas de changements de contexte sur focus
- [ ] **3.2.2**: Changements prévisibles au clavier
- [ ] **4.1.2**: ARIA states et notifications fonctionnent

## 🔧 Dépannage

### Problème: Focus ne se voit pas
**Solution**: Vérifier que le CSS a un outline 3px visible
```css
*:focus-visible {
    outline: 3px solid #1f3a7d;
}
```

### Problème: Flèches ne fonctionnent pas
**Solution**: 
1. Vérifier que keyboard-navigation.js est chargé
2. Vérifier la console pour les erreurs
3. Vérifier que e.preventDefault() est appelé

### Problème: Sidebar et Main ne communiquent pas
**Solution**:
1. Vérifier les sélecteurs CSS:
   - Sidebar: `aside`, `.sidebar`, `[data-role="sidebar"]`
   - Main: `main`, `.main-content`, `.content-area`, `[role="main"]`
2. Ajouter les bonnes classes/roles si manquants

## 📝 Notes d'Implémentation

- Tous les selectors de la navigation doivent matcher le HTML réel
- Si le structure HTML change, mettre à jour keyboard-navigation.js
- Tester sur plusieurs navigateurs (Chrome, Firefox, Safari, Edge)
- Tester avec des screen readers (NVDA, JAWS, VoiceOver)

---

**Dernière mise à jour**: 7 février 2026
**Statut**: ✅ En production
