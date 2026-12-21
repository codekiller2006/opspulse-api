from fastapi import APIRouter, Depends, HTTPException, status
from app.dependencies import CurrentUserDep, TicketServiceDep, get_current_user
from app.schemas.ticket import TicketCreate, TicketRead, TicketStatus

router = APIRouter(
    prefix="/tickets",
    tags=["tickets"],
    dependencies=[Depends(get_current_user)],
)


@router.post("", response_model=TicketRead, status_code=status.HTTP_201_CREATED)
def create_ticket(
    payload: TicketCreate,
    service: TicketServiceDep,
    current_user: CurrentUserDep,
):
    return service.create_ticket(payload, owner_id=current_user.id)


@router.get("", response_model=list[TicketRead])
def list_tickets(
    service: TicketServiceDep,
    current_user: CurrentUserDep,
    ticket_status: TicketStatus | None = None,
):
    return service.list_tickets(owner_id=current_user.id, status=ticket_status)


@router.get("/{ticket_id}", response_model=TicketRead)
def get_ticket(
    ticket_id: int,
    service: TicketServiceDep,
    current_user: CurrentUserDep,
):
    ticket = service.get_ticket(ticket_id, owner_id=current_user.id)
    if ticket is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Ticket {ticket_id} not found",
        )
    return ticket