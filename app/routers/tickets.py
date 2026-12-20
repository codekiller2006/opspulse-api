from fastapi import APIRouter, Depends, HTTPException, status
from app.dependencies import TicketServiceDep, get_current_user
from app.schemas.ticket import TicketCreate, TicketRead, TicketStatus

router = APIRouter(
    prefix="/tickets",
    tags=["tickets"],
    dependencies=[Depends(get_current_user)],
)


@router.post("", response_model=TicketRead, status_code=status.HTTP_201_CREATED)
def create_ticket(payload: TicketCreate, service: TicketServiceDep) -> TicketRead:
    return service.create_ticket(payload)


@router.get("", response_model=list[TicketRead])
def list_tickets(
    service: TicketServiceDep,
    ticket_status: TicketStatus | None = None,
) -> list[TicketRead]:
    return service.list_tickets(status=ticket_status)


@router.get("/{ticket_id}", response_model=TicketRead)
def get_ticket(ticket_id: int, service: TicketServiceDep) -> TicketRead:
    ticket = service.get_ticket(ticket_id)
    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Ticket {ticket_id} not found",
        )
    return ticket