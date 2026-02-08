"""
Seed data for testing
Insère des données de test dans la base de données
"""

from datetime import datetime, timedelta, date
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models import (
    User, Eleve, Formation, Niveau, Seance, Presence, Inscription, Certificat
)
from app.core.security import get_password_hash


def seed_database():
    """Populate database with test data"""
    
    # Créer les tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # 1. Créer des utilisateurs
        print("Creating users...")
        
        formateur = User(
            username="formateur1",
            email="formateur@astab.com",
            hashed_password=get_password_hash("password123"),
            full_name="Jean Dupont",
            role="formateur",
            is_active=True
        )
        db.add(formateur)
        db.flush()
        
        eleve1_user = User(
            username="eleve1",
            email="eleve1@astab.com",
            hashed_password=get_password_hash("password123"),
            full_name="Sophie Martin",
            role="eleve",
            is_active=True
        )
        
        eleve2_user = User(
            username="eleve2",
            email="eleve2@astab.com",
            hashed_password=get_password_hash("password123"),
            full_name="Lucas Dubois",
            role="eleve",
            is_active=True
        )
        
        eleve3_user = User(
            username="eleve3",
            email="eleve3@astab.com",
            hashed_password=get_password_hash("password123"),
            full_name="Marie Lefebvre",
            role="eleve",
            is_active=True
        )
        
        db.add_all([eleve1_user, eleve2_user, eleve3_user])
        db.flush()
        
        # 2. Créer des élèves
        print("Creating eleves...")
        
        eleve1 = Eleve(
            user_id=eleve1_user.id,
            matricule="EL001",
            date_inscription=datetime.utcnow()
        )
        
        eleve2 = Eleve(
            user_id=eleve2_user.id,
            matricule="EL002",
            date_inscription=datetime.utcnow()
        )
        
        eleve3 = Eleve(
            user_id=eleve3_user.id,
            matricule="EL003",
            date_inscription=datetime.utcnow()
        )
        
        db.add_all([eleve1, eleve2, eleve3])
        db.flush()
        
        # 3. Créer des formations
        print("Creating formations...")
        
        formation = Formation(
            title="Python Avancé",
            description="Formation complète Python pour développeurs",
            formateur_id=formateur.id,
            duration_hours=40.0,
            start_date=datetime.utcnow(),
            end_date=datetime.utcnow() + timedelta(days=30)
        )
        
        db.add(formation)
        db.flush()
        
        # 4. Créer des niveaux
        print("Creating niveaux...")
        
        niveaux = []
        for i in range(1, 5):
            niveau = Niveau(
                name=f"Niveau {i}: {'Débutant' if i==1 else 'Intermédiaire' if i==2 else 'Avancé' if i==3 else 'Expert'}",
                description=f"Niveau {i} de la formation Python"
            )
            niveaux.append(niveau)
            db.add(niveau)
        db.flush()
        
        # 5. Créer des séances
        print("Creating seances...")
        
        seances = []
        today = date.today()
        for i in range(1, 7):  # 6 séances
            seance = Seance(
                formation_id=formation.id,
                title=f"Séance {i}: Introduction aux concepts",
                date=datetime.combine(today - timedelta(days=10-i), datetime.min.time()),
                duration_minutes=120,
                location="Salle A101"
            )
            seances.append(seance)
            db.add(seance)
        db.flush()
        
        # 6. Créer des inscriptions
        print("Creating inscriptions...")
        
        inscriptions = []
        for eleve in [eleve1, eleve2, eleve3]:
            inscription = Inscription(
                eleve_id=eleve.id,
                formation_id=formation.id,
                niveau_id=niveaux[0].id,
                status="active",
                niveau_validation_count=0,
                is_completed=False
            )
            inscriptions.append(inscription)
            db.add(inscription)
        db.flush()
        
        # 7. Créer des enregistrements de présence
        print("Creating presences...")
        
        # Sophie: 5/6 présentes + 1 absence
        for i, seance in enumerate(seances):
            presence = Presence(
                inscription_id=inscriptions[0].id,
                seance_id=seance.id,
                present=(i < 5),  # Présente aux 5 premières séances
                justified_absence=False,
                rattrapage=False,
                status="present" if i < 5 else "absent"
            )
            db.add(presence)
        
        # Lucas: 4/6 présentes + 2 absences
        for i, seance in enumerate(seances):
            presence = Presence(
                inscription_id=inscriptions[1].id,
                seance_id=seance.id,
                present=(i < 4),  # Présent aux 4 premières séances
                justified_absence=False,
                rattrapage=False,
                status="present" if i < 4 else "absent"
            )
            db.add(presence)
        
        # Marie: 3/6 présentes + 3 absences (dont 1 justifiée)
        for i, seance in enumerate(seances):
            present = i < 3
            justified = (i == 3)  # 4ème séance absence justifiée
            presence = Presence(
                inscription_id=inscriptions[2].id,
                seance_id=seance.id,
                present=present,
                justified_absence=justified,
                rattrapage=False,
                status="present" if present else ("justified_absent" if justified else "absent")
            )
            db.add(presence)
        
        db.commit()
        
        print("\n✓ Seed data created successfully!")
        print(f"  - {len([formateur])} Formateur")
        print(f"  - {len([eleve1, eleve2, eleve3])} Élèves")
        print(f"  - {len([formation])} Formation")
        print(f"  - {len(niveaux)} Niveaux")
        print(f"  - {len(seances)} Séances")
        print(f"  - {len(inscriptions)} Inscriptions")
        print(f"  - {len(seances) * len(inscriptions)} Enregistrements de présence")
        
    except Exception as e:
        print(f"Error creating seed data: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    print("ASTBA Database Seed Data")
    print("=" * 50)
    seed_database()
    print("=" * 50)
    print("Database ready for testing!")
