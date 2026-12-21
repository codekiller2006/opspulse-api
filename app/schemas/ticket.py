from datetime import datetime
from enum import Enum
from pydantic import BaseModel, ConfigDict, Field

class TicketStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    resolved = "resolved"


class TicketPriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class TicketCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=120)
    description: str = Field(..., min_length=1)
    priority: TicketPriority = TicketPriority.medium


class TicketRead(TicketCreate):
    model_config = ConfigDict(from_attributes=True)
    
    owner_id: int
    id: int
    status: TicketStatus
    created_at: datetime