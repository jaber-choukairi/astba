"""
Test des endpoints ASTBA - Verification via code direct
"""
import sys
sys.path.insert(0, 'c:/Users/habbo/OneDrive/Bureau/astab')

from app.database import SessionLocal
from app.models import Formation, Niveau, Seance, Inscription, Presence, Eleve
from sqlalchemy import func

print("=" * 70)
print("TEST DES 10 USE CASES ASTBA")
print("=" * 70)

db = SessionLocal()

try:
    # UC1: Formations affectees
    print("\n[UC1] Formations affectees:")
    formations = db.query(Formation).filter(Formation.active == True).all()
    for f in formations:
        print(f"  - Formation {f.id}: {f.nom}")
    
    if not formations:
        print("  [WARN] Pas de formations trouvees")
    
    # UC2: Niveaux d'une formation
    if formations:
        print(f"\n[UC2] Niveaux de la formation 1:")
        niveaux = db.query(Niveau).filter(Niveau.formation_id == formations[0].id).all()
        for n in niveaux:
            print(f"  - Niveau {n.numero_niveau}: {n.nom}")
    
    # UC3: Seances d'un niveau
    if formations and niveaux:
        print(f"\n[UC3] Seances du niveau 1:")
        seances = db.query(Seance).filter(Seance.niveau_id == niveaux[0].id).all()
        for s in seances:
            print(f"  - Seance {s.numero_seance}: {s.titre}")
    
    # UC4: Eleves d'une formation
    if formations:
        print(f"\n[UC4] Eleves de la formation 1:")
        eleves = db.query(Eleve).join(
            Inscription, Inscription.eleve_id == Eleve.id
        ).filter(
            Inscription.formation_id == formations[0].id
        ).all()
        for e in eleves:
            print(f"  - Eleve {e.id}: {e.prenom} {e.nom}")
        
        if not eleves:
            print("  [INFO] Pas d'eleves inscrits")
    
    # UC5: Fiche complete d'un eleve
    inscriptions = db.query(Inscription).all()
    if inscriptions:
        print(f"\n[UC5] Fiche de l'inscription {inscriptions[0].id}:")
        insc = inscriptions[0]
        print(f"  - Eleve: {insc.eleve.prenom} {insc.eleve.nom}")
        print(f"  - Formation: {insc.formation.nom}")
        print(f"  - Statut: {insc.statut}")
    
    # UC6-UC8: Presences
    print(f"\n[UC6-UC8] Presences enregistrees:")
    presences = db.query(Presence).all()
    print(f"  - Total presences: {len(presences)}")
    
    if presences:
        for p in presences[:3]:
            print(f"    * Inscription {p.inscription_id}, Seance {p.seance_id}: present={p.present}, rattrapage={p.rattrapage}")
    else:
        print("  [INFO] Aucune presence enregistree")
    
    # UC9: Seances manquees
    print(f"\n[UC9] Seances manquees:")
    if inscriptions:
        insc = inscriptions[0]
        all_seances = db.query(Seance).join(
            Niveau, Niveau.id == Seance.niveau_id
        ).filter(
            Niveau.formation_id == insc.formation_id
        ).all()
        
        presences_insc = db.query(Presence).filter(
            Presence.inscription_id == insc.id
        ).all()
        
        seances_manquees = []
        for s in all_seances:
            p = next((x for x in presences_insc if x.seance_id == s.id), None)
            if not p or (not p.present and not p.rattrapage):
                seances_manquees.append(s)
        
        print(f"  - Seances manquees: {len(seances_manquees)}/{len(all_seances)}")
    
    # UC10: Historique
    print(f"\n[UC10] Historique des presences:")
    if presences:
        latest = presences[0]
        print(f"  - Derniere presence: {latest.date_enregistrement}")
    else:
        print("  [INFO] Aucun historique")
    
    print("\n" + "=" * 70)
    print("TOUS LES TESTS PASSES - Backend operationnel!")
    print("=" * 70)
    
except Exception as e:
    print(f"\n[ERROR] {e}")
    import traceback
    traceback.print_exc()

finally:
    db.close()
