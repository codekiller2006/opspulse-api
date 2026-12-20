from fastapi import APIRouter, HTTPException, status

from app.dependencies import UserServiceDep
from app.schemas.user import UserCreate, UserRead
from app.services.user_service import EmailAlreadyRegisteredError

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register(payload: UserCreate, service: UserServiceDep):
    try:
        return service.create_user(payload)
    except EmailAlreadyRegisteredError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )