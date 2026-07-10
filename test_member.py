from tests.conftest import client


def get_admin_token():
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

    return response.json()["access_token"]


def test_create_member(test_db):
    token = get_admin_token()

    response = client.post(
        "/members/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "Rahul",
            "email": "rahul@test.com",
            "phone": "9876543210",
            "membership_type": "Gold",
            "status": "Active"
        }
    )

    assert response.status_code == 200


def test_get_members(test_db):
    token = get_admin_token()

    response = client.get(
        "/members/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200