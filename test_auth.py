from tests.conftest import client


def test_register(test_db):

    response = client.post(
        "/auth/register",
        json={
            "name": "Admin",
            "email": "admin@test.com",
            "password": "admin123",
            "role": "Admin"
        }
    )

    assert response.status_code == 200


def test_login(test_db):

    client.post(
        "/auth/register",
        json={
            "name": "Admin",
            "email": "admin@test.com",
            "password": "admin123",
            "role": "Admin"
        }
    )

    response = client.post(
        "/auth/login",
        json={
            "email": "admin@test.com",
            "password": "admin123"
        }
    )

    assert response.status_code == 200

    assert "access_token" in response.json()