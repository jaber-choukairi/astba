"""
Database Configuration Module
Connection à MySQL avec SQLAlchemy
"""
from sqlalchemy import create_engine, event, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator

# ===== CONFIGURATION MYSQL =====
DB_USER = "root"
DB_PASSWORD = ""  # Sans mot de passe
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "astba_db"

# SQLAlchemy connection string pour PyMySQL
DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Create engine
engine = create_engine(
    DATABASE_URL,
    echo=False,  # Mettre à True pour voir les requêtes SQL
    pool_pre_ping=True,  # Vérifier la connexion avant d'utiliser
    pool_recycle=3600,  # Recycler les connexions toutes les heures
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base pour les models
Base = declarative_base()


# ===== DEPENDENCY =====
def get_db() -> Generator[Session, None, None]:
    """
    Dépendance FastAPI pour obtenir une session DB
    Usage dans routers: async def my_endpoint(db: Session = Depends(get_db))
    """
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()


# ===== INIT DB =====
def init_db():
    """
    Créer toutes les tables (si elles n'existent pas).
    NOTE: La base est construite à partir du schéma MySQL existant.
    """
    Base.metadata.create_all(bind=engine)


# ===== TEST CONNECTION =====
def test_connection():
    """
    Tester la connexion à la base de données
    """
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("[OK] Connection to MySQL successful!")
            return True
    except Exception as e:
        print(f"[ERROR] Connection error: {e}")
        return False
