import json
from app import app


def test_predict_empty_text():
    client = app.test_client()
    resp = client.post('/predict', json={'text': ''})
    assert resp.status_code == 200
    data = resp.get_json()
    assert 'prediction' in data and 'score' in data

