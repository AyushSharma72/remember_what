class AppError(Exception):
    """Base class for errors WE raise on purpose.

    Instead of returning a vague 500, code raises one of these and the
    error handler (piece 3) turns it into a clean JSON response.
    """

    status_code = 500            # HTTP status sent to the client
    code = "INTERNAL_ERROR"      # short machine-readable name; the frontend can check it
    message = "Something went wrong."  # default text shown to the user

    def __init__(self, message: str | None = None, details: list | None = None):
        # If the caller gives a message, use it. Otherwise use the class default.
        self.message = message or self.message
        self.details = details or []  # optional extra info (for example, which field failed)
        super().__init__(self.message)


class NotFoundError(AppError):
    """Something the user asked for doesn't exist (for example, an item id)."""
    status_code = 404
    code = "NOT_FOUND"
    message = "The requested resource was not found."


class ExternalServiceError(AppError):
    """An outside service failed, such as the Gemini LLM or S3 (used in later steps)."""
    status_code = 502
    code = "EXTERNAL_SERVICE_ERROR"
    message = "An external service failed. Please try again."