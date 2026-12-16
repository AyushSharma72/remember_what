import sys
from loguru import logger
from core.config import settings


def setup_logging() -> None:
    logger.remove()  # drop the default handler
    logger.configure(extra={"request_id": "-"}) # add extra reqeuest_id per log 
    logger.add(
        sys.stdout, # where the log will print 
        level=settings.log_level,
        format="{time:HH:mm:ss} | {level: <8} | {extra[request_id]} | {name}: {message}",
    )