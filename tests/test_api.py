import json

import pytest

from app import storage


def s3_object(item_id):
    body = storage.s3.get_object(Bucket=storage.BUCKET_NAME, Key=f"{item_id}.json")["Body"].read()
    return json.loads(body)


def test_health_returns_200(client):
    assert client.get("/health").status_code == 200


def test_get_with_id_returns_item(client):
    client.post("/api/items", json={"id": "apple", "name": "Red Apple"})

    response = client.get("/api/items?id=apple")

    assert response.status_code == 200
    assert response.get_json() == {"id": "apple", "name": "Red Apple"}


def test_get_with_unknown_id_returns_404(client):
    assert client.get("/api/items?id=ghost").status_code == 404


def test_get_with_no_params_returns_all_items(client):
    client.post("/api/items", json={"id": "apple", "name": "Red Apple"})
    client.post("/api/items", json={"id": "pear", "name": "Green Pear"})

    response = client.get("/api/items")

    assert response.status_code == 200
    ids = {item["id"] for item in response.get_json()["items"]}
    assert ids == {"apple", "pear"}


def test_get_with_bad_parameter_returns_400(client):
    assert client.get("/api/items?color=red").status_code == 400


def test_post_stores_item_in_database_and_s3(client):
    response = client.post("/api/items", json={"id": "apple", "name": "Red Apple"})

    assert response.status_code == 201
    assert response.get_json() == {"id": "apple", "name": "Red Apple"}

    db_item = storage.get_item("apple")
    assert db_item == {"id": "apple", "name": "Red Apple"}
    assert s3_object("apple") == db_item


def test_duplicate_post_returns_409(client):
    client.post("/api/items", json={"id": "apple", "name": "Red Apple"})

    response = client.post("/api/items", json={"id": "apple", "name": "Red Apple"})

    assert response.status_code == 409


def test_post_without_id_or_name_returns_400(client):
    assert client.post("/api/items", json={"name": "missing id"}).status_code == 400


def test_put_updates_item_in_database_and_s3(client):
    client.post("/api/items", json={"id": "apple", "name": "Red Apple"})

    response = client.put("/api/items/apple", json={"name": "Green Apple"})

    assert response.status_code == 200
    assert response.get_json() == {"id": "apple", "name": "Green Apple"}

    db_item = storage.get_item("apple")
    assert db_item == {"id": "apple", "name": "Green Apple"}
    assert s3_object("apple") == db_item


def test_put_missing_item_returns_404(client):
    assert client.put("/api/items/ghost", json={"name": "nope"}).status_code == 404


def test_delete_removes_item_from_database_and_s3(client):
    client.post("/api/items", json={"id": "apple", "name": "Red Apple"})

    response = client.delete("/api/items/apple")

    assert response.status_code == 204
    assert storage.get_item("apple") is None
    with pytest.raises(storage.s3.exceptions.NoSuchKey):
        storage.s3.get_object(Bucket=storage.BUCKET_NAME, Key="apple.json")


def test_delete_missing_item_returns_404(client):
    assert client.delete("/api/items/ghost").status_code == 404
