import time
import uuid

from fastapi import Request
from loguru import logger


async def request_context(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID") or uuid.uuid4().hex[:12]
    request.state.request_id = request_id 
    start = time.perf_counter()
    with logger.contextualize(request_id=request_id):
        response = await call_next(request)
        ms = (time.perf_counter() - start) * 1000
        logger.info("{} {} -> {} {:.1f}ms", request.method, request.url.path, response.status_code, ms)
    response.headers["X-Request-ID"] = request_id
    return response