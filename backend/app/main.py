import logging
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy import text
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.identity import router
from app.core.config import get_settings
from app.core.database import engine

logger = logging.getLogger("royal_luxury")
app = FastAPI(title="Royal Luxury API", version="0.1.0")


@app.middleware("http")
async def security_headers(request: Request, call_next):
    request_id = str(uuid4())
    if request.method not in {"GET", "HEAD", "OPTIONS"}:
        if request.headers.get("origin") != get_settings().public_origin:
            response = JSONResponse(
                {"code": "invalid_origin", "request_id": request_id}, status_code=403
            )
        else:
            response = await call_next(request)
    else:
        response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "same-origin"
    response.headers["Cache-Control"] = "no-store"
    return response


@app.exception_handler(StarletteHTTPException)
async def http_error(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        {
            "type": "about:blank",
            "title": "Request failed",
            "status": exc.status_code,
            "code": str(exc.detail),
        },
        status_code=exc.status_code,
        media_type="application/problem+json",
    )


@app.get("/health/live", tags=["health"])
def live():
    return {"status": "ok"}


@app.get("/health/ready", tags=["health"])
def ready():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except Exception:
        logger.exception("Database readiness check failed")
        return JSONResponse({"status": "unavailable"}, status_code=503)
    return {"status": "ready"}


app.include_router(router, prefix="/api/v1")
