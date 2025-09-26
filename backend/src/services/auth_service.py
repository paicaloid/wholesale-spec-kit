from typing import Optional

# Temporary in-memory PINs for MVP
PIN_USERS = {
    "1234": {
        "id": "00000000-0000-0000-0000-000000000123",
        "role": "cashier",
        "name": "Cashier",
    },
    "9999": {
        "id": "00000000-0000-0000-0000-000000000999",
        "role": "manager",
        "name": "Manager",
    },
}


def verify_pin(pin: str) -> Optional[dict]:
    return PIN_USERS.get(pin)


def issue_token(user: dict) -> str:
    # Simple opaque token for MVP; replace with JWT later
    return f"token-{user['id']}"
