import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app
from db.database import Base, get_db

# Use in-memory SQLite for tests
TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Task Manager API is running" in response.json()["message"]


def test_register_user():
    response = client.post("/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data


def test_register_duplicate_username():
    client.post("/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword"
    })
    response = client.post("/register", json={
        "username": "testuser",
        "email": "other@example.com",
        "password": "testpassword"
    })
    assert response.status_code == 400


def test_login():
    client.post("/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword"
    })
    response = client.post("/login", json={
        "username": "testuser",
        "password": "testpassword"
    })
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password():
    client.post("/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword"
    })
    response = client.post("/login", json={
        "username": "testuser",
        "password": "wrongpassword"
    })
    assert response.status_code == 401


def get_auth_headers():
    client.post("/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword"
    })
    response = client.post("/login", json={
        "username": "testuser",
        "password": "testpassword"
    })
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_task():
    headers = get_auth_headers()
    response = client.post("/tasks", json={
        "title": "Test Task",
        "description": "This is a test task"
    }, headers=headers)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["completed"] == False


def test_get_tasks():
    headers = get_auth_headers()
    client.post("/tasks", json={"title": "Task 1"}, headers=headers)
    client.post("/tasks", json={"title": "Task 2"}, headers=headers)
    response = client.get("/tasks", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 2


def test_get_task_by_id():
    headers = get_auth_headers()
    create_response = client.post("/tasks", json={"title": "Task 1"}, headers=headers)
    task_id = create_response.json()["id"]
    response = client.get(f"/tasks/{task_id}", headers=headers)
    assert response.status_code == 200
    assert response.json()["title"] == "Task 1"


def test_update_task():
    headers = get_auth_headers()
    create_response = client.post("/tasks", json={"title": "Task 1"}, headers=headers)
    task_id = create_response.json()["id"]
    response = client.put(f"/tasks/{task_id}", json={"completed": True}, headers=headers)
    assert response.status_code == 200
    assert response.json()["completed"] == True


def test_delete_task():
    headers = get_auth_headers()
    create_response = client.post("/tasks", json={"title": "Task 1"}, headers=headers)
    task_id = create_response.json()["id"]
    response = client.delete(f"/tasks/{task_id}", headers=headers)
    assert response.status_code == 204


def test_filter_completed_tasks():
    headers = get_auth_headers()
    r1 = client.post("/tasks", json={"title": "Task 1"}, headers=headers)
    client.post("/tasks", json={"title": "Task 2"}, headers=headers)
    client.put(f"/tasks/{r1.json()['id']}", json={"completed": True}, headers=headers)

    response = client.get("/tasks?completed=true", headers=headers)
    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_unauthorized_access():
    response = client.get("/tasks")
    assert response.status_code == 401
