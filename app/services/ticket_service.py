from datetime import datetime, timezone
from app.schemas.ticket import TicketCreate, TicketRead, TicketStatus


class TicketService:
    def __init__(self) -> None:
        self._store: dict[int, TicketRead] = {}
        self._next_id: int = 1

    def list_tickets(self, status: TicketStatus | None = None) -> list[TicketRead]:
        tickets = list(self._store.values())
        if status is not None:
            tickets = [t for t in tickets if t.status == status]
        return tickets

    def get_ticket(self, ticket_id: int) -> TicketRead | None:
        return self._store.get(ticket_id)

    def create_ticket(self, payload: TicketCreate) -> TicketRead:
        ticket = TicketRead(
            id=self._next_id,
            status=TicketStatus.open,
            created_at=datetime.now(timezone.utc),
            **payload.model_dump(),
        )
        self._store[self._next_id] = ticket
        self._next_id += 1
        return ticket