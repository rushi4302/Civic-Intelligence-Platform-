from fastapi import APIRouter

router = APIRouter(prefix="/auth")


@router.get("")
def auth_status() -> dict[str, str]:
    return {"module": "auth", "status": "ready"}
