def test_register_returns_user_without_password(client):
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "a@example.com", "password": "password123"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "a@example.com"
    assert data["role"] == "member"
    assert "password" not in data
    assert "hashed_password" not in data


def test_me_returns_current_user(auth_client):
    response = auth_client.get("/api/v1/auth/me")
    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"


def test_register_duplicate_email_returns_409(client):
    payload = {"email": "a@example.com", "password": "password123"}
    first = client.post("/api/v1/auth/register", json=payload)
    assert first.status_code == 201

    second = client.post("/api/v1/auth/register", json=payload)
    assert second.status_code == 409

    upper = client.post(
        "/api/v1/auth/register",
        json={"email": "A@EXAMPLE.COM", "password": "password123"},
    )
    assert upper.status_code == 409


def test_login_wrong_password_returns_401(client):
    client.post(
        "/api/v1/auth/register",
        json={"email": "a@example.com", "password": "password123"},
    )
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "a@example.com", "password": "wrongpassword"},
    )
    assert response.status_code == 401


def test_tampered_token_returns_401(client):
    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": "Bearer not.a.realtoken"},
    )
    assert response.status_code == 401
