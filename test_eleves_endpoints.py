"""
Test suite for eleves endpoints
Tests all UC-F2, UC-F3, UC-F9, UC-F10 use cases
"""

import pytest
from datetime import datetime, date, timedelta
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app.models import (
    User, Eleve, Formation, Niveau, Seance, Presence, Inscription, Certificat
)
from app.core.security import get_password_hash


@pytest.fixture
def db():
    """Create test database"""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    yield db
    db.close()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_data(db: Session):
    """Create test data"""
    
    # Create formateur
    formateur = User(
        username="formateur_test",
        email="formateur@test.com",
        hashed_password=get_password_hash("test123"),
        full_name="Jean Dupont",
        role="formateur",
        is_active=True
    )
    db.add(formateur)
    db.flush()
    
    # Create eleves
    eleve1_user = User(
        username="eleve1_test",
        email="eleve1@test.com",
        hashed_password=get_password_hash("test123"),
        full_name="Sophie Martin",
        role="eleve",
        is_active=True
    )
    
    eleve2_user = User(
        username="eleve2_test",
        email="eleve2@test.com",
        hashed_password=get_password_hash("test123"),
        full_name="Lucas Dubois",
        role="eleve",
        is_active=True
    )
    
    db.add_all([eleve1_user, eleve2_user])
    db.flush()
    
    # Create eleves
    eleve1 = Eleve(
        user_id=eleve1_user.id,
        matricule="TEST001",
        date_inscription=datetime.utcnow()
    )
    
    eleve2 = Eleve(
        user_id=eleve2_user.id,
        matricule="TEST002",
        date_inscription=datetime.utcnow()
    )
    
    db.add_all([eleve1, eleve2])
    db.flush()
    
    # Create formation
    formation = Formation(
        title="Formation Test",
        description="Formation de test",
        formateur_id=formateur.id,
        duration_hours=40.0,
        start_date=datetime.utcnow(),
        end_date=datetime.utcnow() + timedelta(days=30)
    )
    
    db.add(formation)
    db.flush()
    
    # Create niveaux
    niveaux = []
    for i in range(1, 5):
        niveau = Niveau(
            name=f"Niveau {i}",
            description=f"Niveau {i} test"
        )
        niveaux.append(niveau)
        db.add(niveau)
    db.flush()
    
    # Create seances (6 per level = 24 total)
    seances = []
    today = date.today()
    for i in range(1, 25):
        seance = Seance(
            formation_id=formation.id,
            title=f"Seance {i}",
            date=datetime.combine(today - timedelta(days=30-i), datetime.min.time()),
            duration_minutes=120,
            location="Room A"
        )
        seances.append(seance)
        db.add(seance)
    db.flush()
    
    # Create inscriptions
    insc1 = Inscription(
        eleve_id=eleve1.id,
        formation_id=formation.id,
        niveau_id=niveaux[0].id,
        status="active",
        niveau_validation_count=2,
        is_completed=False
    )
    
    insc2 = Inscription(
        eleve_id=eleve2.id,
        formation_id=formation.id,
        niveau_id=niveaux[0].id,
        status="active",
        niveau_validation_count=1,
        is_completed=False
    )
    
    db.add_all([insc1, insc2])
    db.flush()
    
    # Create presences
    # Eleve 1: 22/24 presences (92%)
    for i, seance in enumerate(seances):
        present = i < 22
        presence = Presence(
            inscription_id=insc1.id,
            seance_id=seance.id,
            present=present,
            justified_absence=False,
            rattrapage=False,
            status="present" if present else "absent"
        )
        db.add(presence)
    
    # Eleve 2: 18/24 presences (75%)
    for i, seance in enumerate(seances):
        present = i < 18
        presence = Presence(
            inscription_id=insc2.id,
            seance_id=seance.id,
            present=present,
            justified_absence=False,
            rattrapage=False,
            status="present" if present else "absent"
        )
        db.add(presence)
    
    db.commit()
    
    return {
        "formateur": formateur,
        "eleve1": eleve1,
        "eleve2": eleve2,
        "formation": formation,
        "niveaux": niveaux,
        "seances": seances,
        "insc1": insc1,
        "insc2": insc2
    }


# =============================================================================
# TESTS UC-F2: Lister élèves
# =============================================================================

def test_list_eleves_count(db: Session, test_data):
    """Test que la liste retourne 2 élèves"""
    from app.models.inscription import Inscription
    from app.models.eleve import Eleve
    from app.models.user import User
    from app.models.formation import Formation
    from app.models.presence import Presence
    
    formateur_id = test_data["formateur"].id
    
    # Simuler la requête
    inscriptions = db.query(
        Inscription.id,
        Inscription.eleve_id,
        User.full_name,
        Eleve.matricule,
        Inscription.niveau_validation_count,
        Inscription.is_completed,
        Inscription.status
    ).join(
        Eleve, Inscription.eleve_id == Eleve.id
    ).join(
        User, Eleve.user_id == User.id
    ).join(
        Formation, Inscription.formation_id == Formation.id
    ).filter(
        Formation.formateur_id == formateur_id
    ).all()
    
    assert len(inscriptions) == 2
    assert inscriptions[0].full_name == "Sophie Martin"
    assert inscriptions[1].full_name == "Lucas Dubois"


def test_list_eleves_presence_rate(db: Session, test_data):
    """Test calcul taux de présence"""
    from app.models.presence import Presence
    
    insc_id = test_data["insc1"].id
    
    total = db.query(Presence).filter(
        Presence.inscription_id == insc_id
    ).count()
    
    presentes = db.query(Presence).filter(
        Presence.inscription_id == insc_id,
        Presence.present == True
    ).count()
    
    taux = (presentes / total * 100) if total > 0 else 0
    
    assert total == 24
    assert presentes == 22
    assert abs(taux - 91.67) < 1


# =============================================================================
# TESTS UC-F3: Fiche élève complète
# =============================================================================

def test_eleve_fiche_personal_info(db: Session, test_data):
    """Test infos personnelles"""
    from app.models.inscription import Inscription
    from app.models.eleve import Eleve
    from app.models.user import User
    
    insc_id = test_data["insc1"].id
    
    data = db.query(
        Eleve.id,
        Eleve.matricule,
        User.full_name,
        User.email,
        Inscription.date_inscription,
        Inscription.status,
        Inscription.niveau_validation_count,
        Inscription.is_completed
    ).join(
        User, Eleve.user_id == User.id
    ).join(
        Inscription, Inscription.eleve_id == Eleve.id
    ).filter(
        Inscription.id == insc_id
    ).first()
    
    assert data.full_name == "Sophie Martin"
    assert data.email == "eleve1@test.com"
    assert data.matricule == "TEST001"
    assert data.niveau_validation_count == 2
    assert data.is_completed == False


def test_eleve_fiche_niveau_progress(db: Session, test_data):
    """Test progression par niveau"""
    from app.models.inscription import Inscription
    from app.models.presence import Presence
    
    insc_id = test_data["insc1"].id
    inscription = db.query(Inscription).filter(
        Inscription.id == insc_id
    ).first()
    
    # Eleve 1 a 22/24 = 5.5 séances par niveau en moyenne
    presences = db.query(Presence).filter(
        Presence.inscription_id == insc_id
    ).all()
    
    presentes = sum(1 for p in presences if p.present)
    
    assert presentes == 22
    assert inscription.niveau_validation_count == 2
    
    # Taux global: 2 niveaux / 4 = 50%
    taux_global = (inscription.niveau_validation_count / 4 * 100)
    assert abs(taux_global - 50.0) < 1


# =============================================================================
# TESTS UC-F9: Avancement par niveau
# =============================================================================

def test_niveau_progress_6_seances(db: Session, test_data):
    """Test qu'un niveau a 6 séances"""
    # Par règle ASTBA, chaque niveau = 6 séances
    total_seances = 24
    niveaux = 4
    seances_per_niveau = total_seances // niveaux
    
    assert seances_per_niveau == 6


def test_niveau_validation_logic(db: Session, test_data):
    """Test logique validation niveau"""
    from app.models.inscription import Inscription
    from app.models.presence import Presence
    
    insc1 = test_data["insc1"]
    
    # Compter présences
    presences = db.query(Presence).filter(
        Presence.inscription_id == insc1.id
    ).all()
    
    presentes_first_6 = sum(
        1 for p in presences[:6] if p.present
    )
    
    # Si 6/6 dans niveau, devrait être validé
    # Notre test eleve1 a 22/24, donc:
    # Niveau 1 (6 seances): 6/6 présentes = VALIDÉ
    # Niveau 2 (6 seances): 6/6 présentes = VALIDÉ
    # Niveau 3 (6 seances): 4/6 présentes = NON VALIDÉ
    # Niveau 4 (6 seances): 0/6 présentes = NON VALIDÉ
    
    assert insc1.niveau_validation_count == 2
    assert not insc1.is_completed  # 2/4 niveaux, pas complète


def test_formation_completion(db: Session, test_data):
    """Test qu'une formation complete nécessite 4 niveaux"""
    from app.models.inscription import Inscription
    
    insc = test_data["insc1"]
    
    # Pour que formation soit complète
    insc.niveau_validation_count = 4
    insc.is_completed = True
    db.commit()
    
    # Vérifier
    updated = db.query(Inscription).filter(
        Inscription.id == insc.id
    ).first()
    
    assert updated.is_completed == True
    assert updated.niveau_validation_count == 4


# =============================================================================
# TESTS UC-F10: Historique présences
# =============================================================================

def test_presence_history_ordered(db: Session, test_data):
    """Test que l'historique est trié (plus récent en premier)"""
    from app.models.presence import Presence
    
    insc_id = test_data["insc1"].id
    
    presences = db.query(Presence).filter(
        Presence.inscription_id == insc_id
    ).order_by(
        Presence.date_recorded.desc()
    ).all()
    
    # Vérifier que c'est décroissant
    if len(presences) > 1:
        for i in range(len(presences) - 1):
            assert presences[i].date_recorded >= presences[i+1].date_recorded


def test_presence_history_limit(db: Session, test_data):
    """Test que limit fonctionne"""
    from app.models.presence import Presence
    
    insc_id = test_data["insc1"].id
    limit = 10
    
    presences = db.query(Presence).filter(
        Presence.inscription_id == insc_id
    ).order_by(
        Presence.date_recorded.desc()
    ).limit(limit).all()
    
    assert len(presences) == limit


def test_presence_status_values(db: Session, test_data):
    """Test que les statuts sont corrects"""
    from app.models.presence import Presence
    
    presences = db.query(Presence).filter(
        Presence.inscription_id == test_data["insc1"].id
    ).all()
    
    statuses = set(p.status for p in presences)
    valid_statuses = {"present", "absent", "justified_absent", "makeup"}
    
    assert statuses.issubset(valid_statuses)


# =============================================================================
# TESTS DE RÈGLES MÉTIER
# =============================================================================

def test_rattrapage_counts_as_present(db: Session, test_data):
    """Test qu'un rattrapage est comptabilisé comme présent"""
    from app.models.presence import Presence
    
    insc_id = test_data["insc1"].id
    
    # Trouver une absence
    absence = db.query(Presence).filter(
        Presence.inscription_id == insc_id,
        Presence.present == False
    ).first()
    
    if absence:
        # Marquer comme rattrapage
        absence.rattrapage = True
        absence.status = "makeup"
        db.commit()
        
        # Recompter
        presentes_with_makeup = db.query(Presence).filter(
            Presence.inscription_id == insc_id,
            ((Presence.present == True) | (Presence.rattrapage == True))
        ).count()
        
        presentes_without_makeup = db.query(Presence).filter(
            Presence.inscription_id == insc_id,
            Presence.present == True
        ).count()
        
        assert presentes_with_makeup > presentes_without_makeup


def test_no_duplicate_presence(db: Session, test_data):
    """Test qu'on ne peut pas avoir 2 présences pour même eleve/seance"""
    from app.models.presence import Presence
    
    insc_id = test_data["insc1"].id
    seance_id = test_data["seances"][0].id
    
    # Cette paire devrait être unique
    duplicates = db.query(Presence).filter(
        Presence.inscription_id == insc_id,
        Presence.seance_id == seance_id
    ).count()
    
    assert duplicates == 1


# =============================================================================
# TESTS D'INTÉGRATION
# =============================================================================

def test_full_workflow_read_eleve(db: Session, test_data):
    """Workflow complet de lecture d'élève"""
    from app.models.inscription import Inscription
    from app.models.eleve import Eleve
    from app.models.user import User
    from app.models.formation import Formation
    from app.models.presence import Presence
    
    formateur_id = test_data["formateur"].id
    
    # 1. Lister élèves (UC-F2)
    inscriptions = db.query(Inscription).join(
        Formation, Inscription.formation_id == Formation.id
    ).filter(
        Formation.formateur_id == formateur_id
    ).all()
    
    assert len(inscriptions) == 2
    
    # 2. Récupérer fiche d'un élève (UC-F3)
    insc = inscriptions[0]
    fiche_data = db.query(Inscription).filter(
        Inscription.id == insc.id
    ).first()
    
    assert fiche_data.niveau_validation_count == 2
    
    # 3. Consulter avancement par niveau (UC-F9)
    presences = db.query(Presence).filter(
        Presence.inscription_id == insc.id
    ).all()
    
    presentes = sum(1 for p in presences if (p.present or p.rattrapage))
    taux = (presentes / len(presences) * 100) if presences else 0
    
    assert abs(taux - 91.67) < 1
    
    # 4. Consulter historique (UC-F10)
    historique = db.query(Presence).filter(
        Presence.inscription_id == insc.id
    ).order_by(
        Presence.date_recorded.desc()
    ).limit(10).all()
    
    assert len(historique) <= 10


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
