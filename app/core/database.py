from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import PROJECT_ROOT


DATABASE_PATH = PROJECT_ROOT / "data" / "atlas.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH}"


engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


class Base(DeclarativeBase):
    """
    Base class for all database models.
    """
    pass


def init_database():
    """
    Create all database tables.
    """

    # Import models so SQLAlchemy knows about them
    from app.models import job
    from app.models import skill
    from app.models import job_skill
    from app.models import user_profile
    from app.models import career_path
    from app.models import career_skill

    Base.metadata.create_all(bind=engine)