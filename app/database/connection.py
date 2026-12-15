from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.config import get_settings

settings = get_settings()
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False} if settings.database_url.startswith("sqlite") else {},
)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


def create_tables() -> None:
    from app.models.candidate import Candidate
    from app.models.resume import Resume
    from app.models.interview import InterviewSession, InterviewAnswer
    from app.models.result import InterviewResult
    from app.models.user import User, AuthSession
    Base.metadata.create_all(bind=engine)

    if settings.database_url.startswith("sqlite"):
        with engine.begin() as connection:
            columns = connection.exec_driver_sql("PRAGMA table_info(candidates)").fetchall()
            if columns and not any(column[1] == "user_id" for column in columns):
                connection.exec_driver_sql(
                    "ALTER TABLE candidates ADD COLUMN user_id VARCHAR REFERENCES users(user_id)"
                )


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
