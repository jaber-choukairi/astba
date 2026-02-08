"""
Script d'initialisation de la base de données avec données de test

Crée:
- 1 formateur: Belhaj Karim (id=1)
- Formations du formateur
- Niveaux, séances
- Élèves
- Inscriptions
"""

from app.database import SessionLocal, init_db
from app.models import (
    Formateur, Formation, Niveau, Seance,
    Eleve, Inscription, Presence
)
from datetime import date, timedelta

def seed_database():
    """Initialiser la base avec les données de test"""
    
    # Créer les tables
    init_db()
    
    db = SessionLocal()
    
    try:
        # ===== 1. FORMATEUR =====
        # Vérifier si formateur existe déjà
        formateur = db.query(Formateur).filter(Formateur.id == 1).first()
        
        if not formateur:
            formateur = Formateur(
                id=1,
                nom="Belhaj",
                prenom="Karim",
                email="karim.belhaj@astba.tn",
                telephone="+216 98 123 456",
                specialite="Développement Web & Mobile",
                date_embauche=date(2023, 1, 15),
                actif=True
            )
            db.add(formateur)
            print("[+] Formateur créé: Karim Belhaj")
        
        # ===== 2. FORMATIONS =====
        # Vérifier si formations existent
        formations_count = db.query(Formation).filter(Formation.formateur_id == 1).count()
        
        if formations_count == 0:
            formations = [
                Formation(
                    formateur_id=1,
                    nom="Développement Web Full Stack",
                    description="Formation complète en développement web moderne avec React et Node.js",
                    date_creation=date.today(),
                    active=True
                ),
                Formation(
                    formateur_id=1,
                    nom="Data Science & Machine Learning",
                    description="Introduction à la science des données et aux algorithmes ML",
                    date_creation=date.today(),
                    active=True
                ),
                Formation(
                    formateur_id=1,
                    nom="DevOps & Cloud",
                    description="Déploiement et gestion d'applications en cloud",
                    date_creation=date.today(),
                    active=True
                )
            ]
            db.add_all(formations)
            db.flush()
            print("[+] 3 formations créées")
        else:
            formations = db.query(Formation).filter(Formation.formateur_id == 1).all()
        
        # ===== 3. NIVEAUX & SÉANCES =====
        niveaux_count = db.query(Niveau).count()
        
        if niveaux_count == 0:
            for formation in formations:
                for niveau_num in range(1, 5):  # 4 niveaux par formation
                    niveau_names = {
                        1: "Débutant",
                        2: "Intermédiaire",
                        3: "Avancé",
                        4: "Expert"
                    }
                    
                    niveau = Niveau(
                        formation_id=formation.id,
                        numero_niveau=niveau_num,
                        nom=niveau_names[niveau_num]
                    )
                    db.add(niveau)
                    db.flush()
                    
                    # Créer 6 séances par niveau
                    for seance_num in range(1, 7):
                        date_prevue = date.today() + timedelta(days=seance_num * 7)
                        seance = Seance(
                            niveau_id=niveau.id,
                            numero_seance=seance_num,
                            titre=f"Séance {seance_num}: Introduction",
                            description=f"Contenus pédagogiques pour la séance {seance_num}",
                            date_prevue=date_prevue,
                            duree_minutes=120
                        )
                        db.add(seance)
            
            db.flush()
            print("[+] Niveaux et séances créés (4 niveaux x 6 séances par formation)")
        
        # ===== 4. ÉLÈVES =====
        eleves_count = db.query(Eleve).count()
        
        if eleves_count == 0:
            eleves_data = [
                ("Martin", "Lucas", "lucas.martin@example.com"),
                ("Bernard", "Emma", "emma.bernard@example.com"),
                ("Dubois", "Nathan", "nathan.dubois@example.com"),
                ("Thomas", "Chloé", "chloe.thomas@example.com"),
                ("Robert", "Hugo", "hugo.robert@example.com"),
                ("Richard", "Léa", "lea.richard@example.com"),
                ("Petit", "Louis", "louis.petit@example.com"),
                ("Durand", "Manon", "manon.durand@example.com"),
                ("Leroy", "Théo", "theo.leroy@example.com"),
                ("Moreau", "Camille", "camille.moreau@example.com"),
            ]
            
            eleves = []
            for nom, prenom, email in eleves_data:
                eleve = Eleve(
                    nom=nom,
                    prenom=prenom,
                    email=email,
                    telephone="+216 98 000 001",
                    date_naissance=date(2000, 1, 1),
                    adresse="Tunisie",
                    date_inscription=date.today(),
                    actif=True
                )
                eleves.append(eleve)
                db.add(eleve)
            
            db.flush()
            print(f"[+] {len(eleves_data)} élèves créés")
        else:
            eleves = db.query(Eleve).all()
        
        # ===== 5. INSCRIPTIONS =====
        inscriptions_count = db.query(Inscription).count()
        
        if inscriptions_count == 0:
            eleves = db.query(Eleve).all()
            formations = db.query(Formation).all()
            
            for formation in formations:
                for i, eleve in enumerate(eleves[:7]):  # 7 élèves par formation
                    inscription = Inscription(
                        eleve_id=eleve.id,
                        formation_id=formation.id,
                        date_inscription=date.today(),
                        statut="en_cours"
                    )
                    db.add(inscription)
            
            db.flush()
            print("[+] Inscriptions créées")
        
        # ===== COMMIT =====
        db.commit()
        print("\n✅ Base de données initialisée avec succès!")
        print(f"   - 1 Formateur: Karim Belhaj")
        print(f"   - {len(formations)} Formations")
        print(f"   - {len(eleves)} Élèves")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Erreur lors de l'initialisation: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
