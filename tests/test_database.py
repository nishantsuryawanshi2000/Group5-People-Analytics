from sqlalchemy import text
from app.database import engine


def test_database_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        assert result.scalar() == 1


def test_onboarding_events_table_exists():
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT EXISTS (
                    SELECT 1
                    FROM information_schema.tables
                    WHERE table_schema = 'raw'
                    AND table_name = 'onboarding_events'
                )
            """)
        )
        assert result.scalar() is True