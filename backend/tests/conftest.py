import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool


@pytest.fixture
def client(monkeypatch):
    for key in ("DB_ADDR", "DB_NAME", "DB_USER", "DB_PASSWORD"):
        monkeypatch.setenv(key, "test")

    from user_backend.__main__ import app
    from user_backend.db import session
    from user_backend.models.base import Base

    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    monkeypatch.setattr(session, "_session", sessionmaker(bind=engine))
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        engine.dispose()
