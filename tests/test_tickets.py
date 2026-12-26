def test_create_ticket(auth_client):
    response = auth_client.post(
        "/api/v1/tickets",
        json={"title": "DB is down", "description": "Prod Postgres unreachable", "priority": "critical"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["status"] == "closed"
    assert data["priority"] == "critical"


def test_get_missing_ticket_returns_404(auth_client):
    response = auth_client.get("/api/v1/tickets/999")
    assert response.status_code == 404
    

def test_invalid_priority_returns_422(auth_client):
    response = auth_client.post(
            "/api/v1/tickets",
            json={"title": "DB is down", "description": "Prod Postgres unreachable", "priority": "banana"},
        )
    assert response.status_code == 422


def test_list_filters_by_status(auth_client):
    response = auth_client.post(
            "/api/v1/tickets",
            json={"title": "DB is down", "description": "Prod Postgres unreachable", "priority": "critical"}
        )   
    assert response.status_code == 201
    response = auth_client.post(
                "/api/v1/tickets",
                json={"title": "DB is down", "description": "Prod Postges unreachable", "priority": "critical"}
            )  
    assert response.status_code == 201

    response = auth_client.get("/api/v1/tickets?ticket_status=open")
    assert len(response.json()) == 2

    response = auth_client.get("/api/v1/tickets?ticket_status=resolved")
    assert len(response.json()) == 0


def test_tickets_require_auth(client):
    response = client.get("/api/v1/tickets")
    assert response.status_code == 401
