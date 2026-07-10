from tests.conftest import client


def test_subscription_endpoint(test_db):
    response = client.get("/subscriptions/")
    assert response.status_code in [401, 403]