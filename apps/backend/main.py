from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings
from router import chat
from core.logging import setup_logging
from core.middleware import request_context

setup_logging()

app = FastAPI(title="Remember What? API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.cors_origins],
    allow_methods=["*"],
    allow_headers=["*"],
)
# run request_context around every HTTP request 
app.middleware("http")(request_context)

app.include_router(chat.router)


@app.get("/health")
def health():
    return {"status": "ok"}