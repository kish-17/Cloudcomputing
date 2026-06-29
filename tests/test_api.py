import pytest

from app import create_app


@pytest.fixture
def client():
    # Gives each test its own fresh app and empty in-memory data.
    return create_app().test_client()


def test_health_returns_200(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() is not None


def test_get_items_returns_200_and_empty_list(client):
    response = client.get("/api/items")

    assert response.status_code == 200
    assert response.get_json()["items"] == []


def test_post_item_returns_201_and_created_item(client):
    response = client.post("/api/items", json={"name": "first item"})

    assert response.status_code == 201
    created = response.get_json()
    assert created["name"] == "first item"
    assert "id" in created


def test_get_one_item_returns_200_and_item(client):
    created = client.post("/api/items", json={"name": "first item"}).get_json()

    response = client.get(f"/api/items/{created['id']}")

    assert response.status_code == 200
    assert response.get_json() == created


def test_put_item_returns_200_and_updates_item(client):
    created = client.post("/api/items", json={"name": "old name"}).get_json()

    response = client.put(f"/api/items/{created['id']}", json={"name": "new name"})

    assert response.status_code == 200
    updated = response.get_json()
    assert updated["id"] == created["id"]
    assert updated["name"] == "new name"


def test_delete_item_returns_204_and_removes_item(client):
    created = client.post("/api/items", json={"name": "delete me"}).get_json()

    response = client.delete(f"/api/items/{created['id']}")

    assert response.status_code == 204
    assert client.get(f"/api/items/{created['id']}").status_code == 404


def test_post_item_without_name_returns_400(client):
    response = client.post("/api/items", json={})

    assert response.status_code == 400
    assert "error" in response.get_json()
