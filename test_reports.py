from tests.conftest import client


def test_reports_endpoint(test_db):
    response = client.get("/reports/active-subscriptions")
    assert response.status_code in [401, 403]