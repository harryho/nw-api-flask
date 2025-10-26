def test_health_live(client):
    response = client.get("/healthz/live")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_health_ready(client):
    response = client.get("/healthz/ready")
    assert response.status_code == 200
    assert response.json["status"] == "ready"
