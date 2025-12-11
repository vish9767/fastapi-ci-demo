from fastapi.testclient import TestClient
import sys, os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app

client = TestClient(app)

def test_say_hi():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hi sandip how are you!"}
