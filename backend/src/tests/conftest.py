"""
Pytest configuration and shared fixtures.
"""
import pytest
import os
import tempfile
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from pydantic_settings import BaseSettings
from app.database import Base


class TestSettings(BaseSettings):
    """Test settings configuration."""
    APP_NAME: str = "FacturacionDashboard-Test"
    APP_ENV: str = "test"
    DEBUG: bool = True
    SECRET_KEY: str = "test-secret"
    DATABASE_URL: str = "sqlite:///:memory:"
    JWT_SECRET: str = "test-jwt"
    JWT_EXPIRE_MINUTES: int = 60
    ENCRYPTION_KEY: str = "test-key-32chars"
    MAX_UPLOAD_SIZE: int = 10485760
    ALLOWED_EXTENSIONS: str = "pdf,xml,jpg,png"
    UPLOAD_DIR: str = tempfile.mkdtemp()


@pytest.fixture(scope="session")
def test_settings():
    """Override settings for testing."""
    return TestSettings()


@pytest.fixture(scope="function")
def db_engine(test_settings):
    """Create a test database engine with foreign key enforcement."""
    engine = create_engine(
        test_settings.DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
    # Enable foreign key constraints for SQLite
    from sqlalchemy import event
    @event.listens_for(engine, "connect")
    def set_sqlite_pragma(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


@pytest.fixture(scope="function")
def db_session(db_engine):
    """Create a test database session."""
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=db_engine
    )
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()


@pytest.fixture
def sample_xml_path():
    """Path to sample XML invoice fixture."""
    return os.path.join(
        os.path.dirname(__file__),
        "fixtures",
        "sample_invoice.xml"
    )


@pytest.fixture
def sample_xml_cfdi33_path():
    """Path to sample CFDI 3.3 XML invoice fixture."""
    return os.path.join(
        os.path.dirname(__file__),
        "fixtures",
        "sample_invoice_cfdi33.xml"
    )


@pytest.fixture
def sample_pdf_path():
    """Path to sample PDF invoice fixture."""
    return os.path.join(
        os.path.dirname(__file__),
        "fixtures",
        "sample_invoice.pdf"
    )
