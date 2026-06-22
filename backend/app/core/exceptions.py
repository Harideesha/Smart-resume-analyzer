"""Custom exception hierarchy for clean error propagation."""

from fastapi import HTTPException, status


class ResumeAnalyzerError(HTTPException):
    """Base exception for the application."""

    def __init__(self, detail: str, status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR):
        super().__init__(status_code=status_code, detail=detail)


class FileTooLargeError(ResumeAnalyzerError):
    def __init__(self, max_mb: int):
        super().__init__(
            detail=f"File exceeds maximum size of {max_mb}MB",
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
        )


class InvalidFileTypeError(ResumeAnalyzerError):
    def __init__(self):
        super().__init__(
            detail="Only PDF files are accepted",
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
        )


class PDFParsingError(ResumeAnalyzerError):
    def __init__(self):
        super().__init__(
            detail="Failed to extract text from PDF. Ensure the file is not encrypted or image-only.",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        )


class LLMServiceError(ResumeAnalyzerError):
    def __init__(self, detail: str = "LLM service is temporarily unavailable"):
        super().__init__(detail=detail, status_code=status.HTTP_503_SERVICE_UNAVAILABLE)


class EmptyInputError(ResumeAnalyzerError):
    def __init__(self, field: str):
        super().__init__(
            detail=f"The {field} field cannot be empty",
            status_code=status.HTTP_400_BAD_REQUEST,
        )
