from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_add():
    response = client.get("/calculate", params={"operation": "add", "a": 2, "b": 3})
    assert response.status_code == 200
    assert response.json()["result"] == 5


def test_subtract():
    response = client.get("/calculate", params={"operation": "subtract", "a": 5, "b": 3})
    assert response.status_code == 200
    assert response.json()["result"] == 2


def test_multiply():
    response = client.get("/calculate", params={"operation": "multiply", "a": 4, "b": 3})
    assert response.status_code == 200
    assert response.json()["result"] == 12


def test_divide():
    response = client.get("/calculate", params={"operation": "divide", "a": 6, "b": 3})
    assert response.status_code == 200
    assert response.json()["result"] == 2


def test_divide_by_zero():
    response = client.get("/calculate", params={"operation": "divide", "a": 6, "b": 0})
    assert response.status_code == 400
    assert response.json()["detail"] == "Cannot divide by zero"


def test_invalid_operation():
    response = client.get("/calculate", params={"operation": "modulo", "a": 6, "b": 3})
    assert response.status_code == 422
