from fastapi import APIRouter
from app.dependencies import SettingsDep

router = APIRouter(tags=["health"])


@router.get("/health")
def health_check(settings: SettingsDep) -> dict[str, str]:
    return {
        "status": "ok",
        "app": settings.app_name,
        "env": settings.env,
    }