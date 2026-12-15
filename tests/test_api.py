from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Market Pulse Tracker" in response.json()["message"]

def test_create_and_list_alerts():
    res = client.post("/alerts", json={"symbol": "bitcoin", "target_price": 100000.0})
    assert res.status_code == 200
    assert res.json()["status"] == "saved"

    list_res = client.get("/alerts")
    assert list_res.status_code == 200
    assert any(a["symbol"] == "bitcoin" for a in list_res.json())
