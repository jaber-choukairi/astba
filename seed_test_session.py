from datetime import date, datetime
from app.database import SessionLocal
from app.models import Formateur, Formation, Niveau, Seance, Inscription, Eleve

db = SessionLocal()

def seed_test_session():
    print("--- Seeding Test Session ---")
    
    # Get Formateur (Karim Belhaj - ID 1 OR Email)
    formateur = db.query(Formateur).filter(Formateur.id == 1).first()
    
    if not formateur:
        # Check by email to avoid unique constraint error
        formateur = db.query(Formateur).filter(Formateur.email == "karim.belhaj@astba.tn").first()
        
    if not formateur:
        print("Formateur not found. Creating...")
        formateur = Formateur(
            id=1,
            nom="Belhaj",
            prenom="Karim",
            email="karim.belhaj@astba.tn",
            telephone="98765432",
            specialite="Test Specialite",
            date_embauche=date.today(),
            actif=True
        )
        db.add(formateur)
        db.commit()
    else:
        print(f"Formateur found: {formateur.id} - {formateur.email}")
    
    # Get or Create Formation
    formation = db.query(Formation).filter(Formation.formateur_id == formateur.id).first()
    if not formation:
        print("No formation found. Creating 'Formation Test'...")
        formation = Formation(
            nom="Formation Test",
            description="Formation pour test de présence",
            date_debut=date.today(),
            date_fin=date.today(),
            formateur_id=formateur.id,
            active=True
        )
        db.add(formation)
        db.commit()
        db.refresh(formation)
    
    # Get or Create Niveau
    niveau = db.query(Niveau).filter(Niveau.formation_id == formation.id).first()
    if not niveau:
        print("No niveau found. Creating 'Niveau 1'...")
        niveau = Niveau(
            nom="Niveau 1",
            numero_niveau=1,
            formation_id=formation.id
        )
        db.add(niveau)
        db.commit()
        db.refresh(niveau)
        
    # Create Seance for Today
    today = date.today()
    seance = db.query(Seance).filter(Seance.niveau_id == niveau.id, Seance.date_prevue == today).first()
    if not seance:
        print(f"Creating Seance for Today ({today})...")
        seance = Seance(
            titre="Séance de Test Presence",
            description="Séance créée automatiquement pour le test",
            date_prevue=today,
            duree_minutes=120,
            numero_seance=1,
            niveau_id=niveau.id
        )
        db.add(seance)
        db.commit()
        db.refresh(seance)
        print(f"Seance created: ID {seance.id}")
    else:
        print(f"Seance already exists for today: ID {seance.id}")
        
    # Ensure Students
    # Check if student exists first to avoid Duplicate Entry on email
    existing_eleve = db.query(Eleve).filter(Eleve.email == "student.test@example.com").first()
    
    if existing_eleve:
        print(f"Student 'student.test@example.com' already exists (ID: {existing_eleve.id}). Checking inscription...")
        eleve = existing_eleve
    else:
        print("Creating 'Eleve Test'...")
        eleve = Eleve(
            nom="Test",
            prenom="Student",
            email="student.test@example.com",
            date_naissance=date(2000, 1, 1),
            actif=True
        )
        db.add(eleve)
        db.commit()
        db.refresh(eleve)

    # Check Inscription
    existing_inscription = db.query(Inscription).filter(
        Inscription.eleve_id == eleve.id, 
        Inscription.formation_id == formation.id
    ).first()

    if not existing_inscription:
        print("Enrolling student...")
        inscription = Inscription(
            eleve_id=eleve.id,
            formation_id=formation.id,
            date_inscription=date.today(),
            statut="en_cours"
        )
        db.add(inscription)
        db.commit()
        print("Student enrolled.")
    else:
        print("Student already enrolled.")
    
    print("--- Seed Complete ---")

if __name__ == "__main__":
    seed_test_session()
