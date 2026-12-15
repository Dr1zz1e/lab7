import pytest

URL = "/api/v1/users"
USER = {"name": "Anna Smirnova", "age": 21, "male": False}


@pytest.fixture
def user_id(client):
    response = client.post(f"{URL}/", json=USER)
    assert response.status_code == 201
    assert isinstance(response.json(), int)
    return response.json()


def test_get_existing_user(client, user_id):
    response = client.get(f"{URL}/{user_id}")
    assert response.status_code == 200
    assert response.json() == {"id": user_id, **USER}


def test_get_missing_user(client):
    response = client.get(f"{URL}/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_create_user(client, user_id):
    assert client.get(f"{URL}/").json() == [{"id": user_id, **USER}]


def test_invalid_user(client):
    response = client.post(f"{URL}/", json={"name": "Anna"})
    assert response.status_code == 422
    assert client.get(f"{URL}/").json() == []


def test_update_user(client, user_id):
    path = f"{URL}/{user_id}"
    assert client.put(path, json={"name": "Eva"}).status_code == 204
    assert client.get(path).json() == {**USER, "id": user_id, "name": "Eva"}


def test_delete_user(client, user_id):
    response = client.delete(URL, params={"user_id": user_id})
    assert response.status_code == 204
    assert client.get(f"{URL}/{user_id}").status_code == 404
