from pydantic import BaseModel


class ErrorBody(BaseModel):
    code: str                  # machine-readable name, e.g. "NOT_FOUND" 
    message: str               # human-readable text, safe to show to the user
    details: list = []         # optional extras, e.g. which field failed validation
    request_id: str = "-"      # same ID as the X-Request-ID header and the log lines


class ErrorResponse(BaseModel):
    error: ErrorBody           # every error looks like {"error": {...}}