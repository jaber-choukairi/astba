<!-- 
  ============================================
  KEYBOARD NAVIGATION INTEGRATION GUIDE
  ============================================
  
  Ajouter à TOUS les templates HTML (base.html, landing.html, etc.)
  AVANT la fermeture de </body>:

  1. Importer le script:
  <script src="/static/js/keyboard-navigation.js"></script>

  2. Pour les menus/listes, utiliser role="navigation" ou role="menubar"
  
  3. Pour les faux boutons existants, ajouter data-shortcut:
  <a href="/eleves" data-shortcut="eleves" alt="Ouvrir liste des élèves (Alt+E)">Élèves</a>
  
  4. Pour les modales, ajouter role="dialog":
  <div role="dialog" aria-labelledby="modal-title" aria-hidden="false">
    <h2 id="modal-title">Titre</h2>
    ...
    <button>Fermer</button>
  </div>

  5. Pour les lignes de tableau interactives, ajouter role="row":
  <tbody>
    <tr role="row" data-id="123">
      <td>...</td>
    </tr>
  </tbody>

  ============================================
  RACCOURCIS CLAVIER IMPLÉMENTÉS
  ============================================
  
  Alt+E → Liste des élèves
  Alt+P → Prise de présence  
  Alt+S → Paramètres
  Escape → Fermer modales
  Tab → Naviguer entre éléments
  Shift+Tab → Naviguer vers l'arrière
  Entrée → Activer bouton/lien ou envoyer formulaire
  Espace → Cocher/Activer
  Arrow Up/Down → Naviguer dans les lignes de tableau
  
  ============================================
  CONFORMITÉ WCAG 2.1 AA GARANTIE
  ============================================
  
  ✓ WCAG 2.1.1: Keyboard
  ✓ WCAG 2.4.1: Bypass Blocks (skip link)
  ✓ WCAG 2.4.3: Focus Order
  ✓ WCAG 2.4.7: Focus Visible
  ✓ WCAG 2.5.1: Pointer Gestures (keyboard alternative)
  ✓ WCAG 2.5.2: Pointer Cancellation (keyboard confirm)
  
  ============================================
-->
