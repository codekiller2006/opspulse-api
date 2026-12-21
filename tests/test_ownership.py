TICKET = {"title": "DB is down", "description": "Prod Postgres unreachable", "priority": "high"}


def test_user_cannot_read_another_users_ticket(client, make_user_headers):
    alice = make_user_headers("alice@example.com")
    bob = make_user_headers("bob@example.com")

    created = client.post("/api/v1/tickets", json=TICKET, headers=alice)
    assert created.status_code == 201
    ticket_id = created.json()["id"]

    # Alice can see her own ticket
    assert client.get(f"/api/v1/tickets/{ticket_id}", headers=alice).status_code == 200

    # Bob cannot, and gets 404 (not 403) so nothing leaks
    assert client.get(f"/api/v1/tickets/{ticket_id}", headers=bob).status_code == 404
    
def test_list_only_shows_own_tickets(client, make_user_headers):
    alice = make_user_headers("alice@example.com")
    bob = make_user_headers("bob@example.com")

    client.post("/api/v1/tickets", json=TICKET, headers=alice)
    client.post("/api/v1/tickets", json=TICKET, headers=alice)
    client.post("/api/v1/tickets", json=TICKET, headers=bob)

    alice_tickets = client.get("/api/v1/tickets", headers=alice).json()
    assert len(alice_tickets) == 2

    bob_tickets = client.get("/api/v1/tickets", headers=bob).json()
    assert len(bob_tickets) == 1

    bob_id = client.get("/api/v1/auth/me", headers=bob).json()["id"]
    assert all(t["owner_id"] == bob_id for t in bob_tickets)


def test_owner_comes_from_token_not_body(client, make_user_headers):
    alice = make_user_headers("alice@example.com")
    bob = make_user_headers("bob@example.com")
    alice_id = client.get("/api/v1/auth/me", headers=alice).json()["id"]
    bob_id = client.get("/api/v1/auth/me", headers=bob).json()["id"]

    # Alice tries to create a ticket "owned" by Bob
    response = client.post(
        "/api/v1/tickets",
        json={**TICKET, "owner_id": bob_id},
        headers=alice,
    )
    assert response.status_code == 201
    assert response.json()["owner_id"] == alice_id
    assert response.json()["owner_id"] != bob_id
