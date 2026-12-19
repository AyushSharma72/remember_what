from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from loguru import logger
from starlette.exceptions import HTTPException as StarletteHTTPException

from core.exceptions import AppError
from schemas.common import ErrorBody, ErrorResponse


def _request_id(request: Request) -> str:
    # Set by the middleware (request.state.request_id). "-" if the error happened before the middleware ran.
    return getattr(request.state, "request_id", "-")


def _error_response(request: Request, status_code: int, code: str, message: str, details: list | None = None) -> JSONResponse:
    """Builds the one JSON shape every error uses: {"error": {...}}."""
    body = ErrorResponse(
        error=ErrorBody(
            code=code,
            message=message,
            details=details or [],
            request_id=_request_id(request),  
        )
    )
    return JSONResponse(status_code=status_code, content=body.model_dump())


async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    """Errors WE raise on purpose (NotFoundError, ExternalServiceError, ...)."""
    log = logger.bind(request_id=_request_id(request))
    if exc.status_code >= 500:
        log.error("{}: {}", exc.code, exc.message)
    else:
        log.warning("{}: {}", exc.code, exc.message)
    return _error_response(request, exc.status_code, exc.code, exc.message, exc.details)


async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Bad input, e.g. empty text. We list the field and reason only, never the value the user typed, because it may be private."""
    details = [
        {"field": ".".join(str(p) for p in err["loc"][1:]), "message": err["msg"]}
        for err in exc.errors()
    ]
    logger.bind(request_id=_request_id(request)).warning("Validation failed: {}", details)
    return _error_response(request, 422, "VALIDATION_ERROR", "Invalid request.", details)


async def http_error_handler(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    """FastAPI's own errors: wrong URL (404), wrong method (405), etc."""
    code = {404: "NOT_FOUND", 405: "METHOD_NOT_ALLOWED"}.get(exc.status_code, "HTTP_ERROR")
    return _error_response(request, exc.status_code, code, str(exc.detail))


async def unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """Catch-all for bugs and crashes. Full stack trace goes to the log only."""
    logger.bind(request_id=_request_id(request)).exception("Unhandled error")
    return _error_response(request, 500, "INTERNAL_ERROR", "Something went wrong.")