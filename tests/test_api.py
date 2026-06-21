from app import create_app


def test_health_returns_200():
    client = create_app().test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_get_items_returns_200_and_empty_list():
    client = create_app().test_client()

    response = client.get("/api/items")

    assert response.status_code == 200
    assert response.get_json() == {"items": []}


def test_post_item_returns_201_and_created_item():
    client = create_app().test_client()

    response = client.post("/api/items", json={"name": "first item"})

    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "name": "first item"}


def test_get_one_item_returns_200_and_item():
    client = create_app().test_client()
    created = client.post("/api/items", json={"name": "first item"}).get_json()

    response = client.get(f"/api/items/{created['id']}")

    assert response.status_code == 200
    assert response.get_json() == created


def test_put_item_returns_200_and_updates_item():
    client = create_app().test_client()
    created = client.post("/api/items", json={"name": "old name"}).get_json()

    response = client.put(f"/api/items/{created['id']}", json={"name": "new name"})

    assert response.status_code == 200
    assert response.get_json() == {"id": created["id"], "name": "new name"}


def test_delete_item_returns_204_and_removes_item():
    client = create_app().test_client()
    created = client.post("/api/items", json={"name": "delete me"}).get_json()

    response = client.delete(f"/api/items/{created['id']}")

    assert response.status_code == 204
    assert client.get(f"/api/items/{created['id']}").status_code == 404


def test_post_item_without_name_returns_400():
    client = create_app().test_client()

    response = client.post("/api/items", json={})

    assert response.status_code == 400
    assert response.get_json() == {"error": "name is required"}
