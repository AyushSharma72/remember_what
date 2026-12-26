from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from core.config import settings
engine = create_engine(settings.database_url, pool_pre_ping=True,pool_timeout=10, connect_args={"connect_timeout": 5})
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db          # the route and service run here, using this session
    except Exception:
        db.rollback()     # something failed: undo any uncommitted changes
        raise             # re-raise so the handlers in handlers.py still respond
    finally:
        db.close()        # always give the connection back to the pool