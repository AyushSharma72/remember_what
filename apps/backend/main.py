from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException as StarletteHTTPException

from core.config import settings
<<<<<<< Updated upstream
from router import chat
=======
from core.database import engine, get_db
from core.exceptions import AppError
from core.handlers import (
    app_error_handler,
    http_error_handler,
    unhandled_error_handler,
    validation_error_handler,
)
from core.logging import setup_logging
from core.middleware import request_context
from router import chat

setup_logging()
>>>>>>> Stashed changes


@asynccontextmanager
async def lifespan(_app: FastAPI):
    yield
    engine.dispose()


app = FastAPI(title="Remember What? API", lifespan=lifespan)

app.add_exception_handler(AppError, app_error_handler)                       # errors we raise on purpose
app.add_exception_handler(RequestValidationError, validation_error_handler)  # bad input
app.add_exception_handler(StarletteHTTPException, http_error_handler)        # wrong URL or method
app.add_exception_handler(Exception, unhandled_error_handler)                # any other crash

app.add_middleware(
    CORSMiddleware,
<<<<<<< Updated upstream
    allow_origins=[settings.frontend_origin],
=======
    allow_origins=settings.cors_origins,
>>>>>>> Stashed changes
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/api/v1") 


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Database is not reachable.") from exc
    return {"status": "ok"}