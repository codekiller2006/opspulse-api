from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.ticket import Ticket
from app.schemas.ticket import TicketCreate, TicketStatus


class TicketService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_tickets(
        self, owner_id: int, status: TicketStatus | None = None
    ) -> list[Ticket]:
        stmt = (
            select(Ticket)
            .where(Ticket.owner_id == owner_id)
            .order_by(Ticket.created_at.desc())
        )
        if status is not None:
            stmt = stmt.where(Ticket.status == status)
        return list(self.db.scalars(stmt))

    def get_ticket(self, ticket_id: int, owner_id: int) -> Ticket | None:
        stmt = select(Ticket).where(
            Ticket.id == ticket_id,
            Ticket.owner_id == owner_id,
        )
        return self.db.scalar(stmt)

    def create_ticket(self, payload: TicketCreate, owner_id: int) -> Ticket:
        ticket = Ticket(**payload.model_dump(), owner_id=owner_id)
        self.db.add(ticket)
        self.db.commit()
        self.db.refresh(ticket)
        return ticket