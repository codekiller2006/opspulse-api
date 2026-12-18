from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketStatus


class TicketService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_tickets(self, status: TicketStatus | None = None) -> list[Ticket]:
        stmt = select(Ticket).order_by(Ticket.created_at.desc())
        if status is not None:
            stmt = stmt.where(Ticket.status == status)
        return list(self.db.scalars(stmt))

    def get_ticket(self, ticket_id: int) -> Ticket | None:
        return self.db.get(Ticket, ticket_id)

    def create_ticket(self, payload: TicketCreate) -> Ticket:
        ticket = Ticket(**payload.model_dump())
        self.db.add(ticket)
        self.db.commit()
        self.db.refresh(ticket)
        return ticket