from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_manifest():
    r = client.get("/mcp/manifest")
    assert r.status_code == 200
    data = r.json()
    assert "tools" in data
    assert any(t["name"] == "echo" for t in data["tools"])


def test_echo_execute():
    payload = {"tool": "echo", "input": {"text": "hello"}}
    r = client.post("/mcp/execute", json=payload)
    assert r.status_code == 200
    assert r.json()["result"]["text"] == "hello"


def test_sum_execute():
    payload = {"tool": "sum", "input": {"numbers": [1, 2, 3.5]}}
    r = client.post("/mcp/execute", json=payload)
    assert r.status_code == 200
    assert abs(r.json()["result"] - 6.5) < 1e-6
