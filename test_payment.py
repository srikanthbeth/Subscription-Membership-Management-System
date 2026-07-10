from tests.conftest import client


def test_payment_endpoint(test_db):
    response = client.get("/payments/")
    assert response.status_code in [401, 403]