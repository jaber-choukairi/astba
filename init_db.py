"""
Database initialization script
Creates all tables from SQLAlchemy models
Run this once to set up the database
"""

from app.database import engine, Base
from app.models import (
    User, 
    Eleve, 
    Formation, 
    Niveau, 
    Seance, 
    Presence, 
    Inscription,
    Certificat
)


def init_db():
    """Initialize database - create all tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully!")
    
    # Verify tables
    print("\nVerifying created tables:")
    inspector_sql = "SELECT name FROM sqlite_master WHERE type='table';"
    print("Tables in database:")
    
    from sqlalchemy import text
    from app.database import SessionLocal
    
    db = SessionLocal()
    try:
        result = db.execute(text(inspector_sql))
        for table in result:
            print(f"  - {table[0]}")
    finally:
        db.close()
    
    print("\n✓ Database initialization complete!")


if __name__ == "__main__":
    init_db()
