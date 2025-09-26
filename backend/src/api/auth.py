from fastapi import APIRouter, HTTPException
from services.auth_service import issue_token, verify_pin

router = APIRouter()


@router.post("/auth/login-pin")
def login_pin(payload: dict):
    pin = payload.get("pin")
    if not pin:
        raise HTTPException(status_code=422, detail="pin is required")
    user = verify_pin(pin)
    if not user:
        raise HTTPException(status_code=401, detail="invalid pin")
    return {"token": issue_token(user), "user": user}
