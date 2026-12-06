from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_assessment():
    response = client.post('/assess', json={'name':'Demo','budget':1000,'committed':900,'monthly_forecast':50,'end_date':'2099-01-01'})
    assert response.status_code == 200
    data = response.json()
    assert data['status'] == 'critical'
    assert float(data['balance']) == 100
    assert float(data['months_to_exhaustion']) == 2

def test_invalid_budget():
    assert client.post('/assess', json={'name':'Demo','budget':0,'committed':0,'monthly_forecast':0,'end_date':'2099-01-01'}).status_code == 422
