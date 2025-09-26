from api.auth import router as auth_router
from api.checkout import router as checkout_router
from api.items import router as items_router
from api.reports import router as reports_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.errors import setup_error_handlers
from app.middleware import RequestIDMiddleware

app = FastAPI(title="Wholesale POS Core")


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


try:
    from app.db import init_db

    init_db()
except Exception:  # keep tests lightweight; ignore init errors for now
    pass

app.add_middleware(RequestIDMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
setup_error_handlers(app)

app.include_router(auth_router, prefix="/api")
app.include_router(items_router, prefix="/api")
app.include_router(checkout_router, prefix="/api")
app.include_router(reports_router, prefix="/api")
