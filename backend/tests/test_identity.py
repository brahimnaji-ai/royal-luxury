import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.database import Base, get_db
from app.main import app
from app.models import identity  # noqa: F401

ORIGIN = "http://localhost:8080"
HEADERS = {"Origin": ORIGIN}
CREDENTIALS = {"email": "customer@example.com", "password": "correct horse battery staple"}


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    factory = sessionmaker(bind=engine, expire_on_commit=False)

    def override_db():
        with factory() as db:
            yield db

    app.dependency_overrides[get_db] = override_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    engine.dispose()


def test_registration_login_logout(client):
    assert client.post("/api/v1/users", json=CREDENTIALS, headers=HEADERS).status_code == 201
    assert client.post("/api/v1/users", json=CREDENTIALS, headers=HEADERS).status_code == 409
    login = client.post("/api/v1/sessions", json=CREDENTIALS, headers=HEADERS)
    assert login.status_code == 201
    assert "HttpOnly" in login.headers["set-cookie"]
    assert "SameSite=lax" in login.headers["set-cookie"]
    assert client.get("/api/v1/users/me").json()["email"] == CREDENTIALS["email"]
    assert client.delete("/api/v1/sessions/current", headers=HEADERS).status_code == 403
    headers = {**HEADERS, "X-CSRF-Token": login.json()["csrf_token"]}
    assert client.delete("/api/v1/sessions/current", headers=headers).status_code == 204
    assert client.get("/api/v1/users/me").status_code == 401


def test_untrusted_origin_is_rejected(client):
    response = client.post(
        "/api/v1/users", json=CREDENTIALS, headers={"Origin": "https://evil.test"}
    )
    assert response.status_code == 403
    assert client.post("/api/v1/users", json=CREDENTIALS).status_code == 403


def test_bad_credentials_and_short_password(client):
    assert client.post("/api/v1/sessions", json=CREDENTIALS, headers=HEADERS).status_code == 401
    bad = {**CREDENTIALS, "password": "short"}
    assert client.post("/api/v1/users", json=bad, headers=HEADERS).status_code == 422
