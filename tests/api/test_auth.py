import json

def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json["status"] == "ok"

def test_login_and_verify(client):
    resp = client.post("/auth/login",
                       json={"username": "admin", "password": "admin123"})
    assert resp.status_code == 200
    token = resp.json["access_token"]

    resp2 = client.get("/auth/verify",
                       headers={"Authorization": f"Bearer {token}"})
    assert resp2.status_code == 200
    assert resp2.json["authenticated"] is True
    assert resp2.json["user"] == "admin"

def test_users_requires_auth(client):
    resp = client.get("/users")
    assert resp.status_code == 401

def test_users_with_auth(client):
    login = client.post("/auth/login",
                        json={"username": "admin", "password": "admin123"})
    token = login.json["access_token"]
    resp = client.get("/users",
                      headers={"Authorization": f"Bearer {token}"})
    assert resp.status_code == 200
    assert isinstance(resp.json, list)
    assert len(resp.json) >= 1
    usernames = [u["user_name"] for u in resp.json]
    assert "admin" in usernames
