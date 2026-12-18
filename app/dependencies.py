from typing import Annotated
from fastapi import Depends
from app.core.config import Settings, get_settings
from app.services.ticket_service import TicketService

_ticket_service = TicketService()


def get_ticket_service() -> TicketService:
    return _ticket_service


SettingsDep = Annotated[Settings, Depends(get_settings)]
TicketServiceDep = Annotated[TicketService, Depends(get_ticket_service)]