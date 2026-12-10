
from app.database import Base, engine

# Import all models so SQLAlchemy registers their tables.
from app.models import (
    User,
    Topology,
    Device,
    Connection,
    Mission,
    UserMission,
    XPTransaction,
    UserProgress,
)


def initialize_database():
    print("Connecting to Neon PostgreSQL...")

    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully!")
    print("NetQuest database initialization complete.")


if __name__ == "__main__":
    initialize_database()
