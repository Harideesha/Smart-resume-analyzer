"""API route handlers — thin layer delegating to services."""

from fastapi import APIRouter, UploadFile, File
from app.core.config import settings
from app.core.exceptions import FileTooLargeError, InvalidFileTypeError
from app.core.logging import get_logger
from app.models.schemas import (
    APIResponse,
    HealthResponse,
    JobMatchRequest,
    ResumeAnalysisResponse,
    JobMatchResponse,
)
from app.services.analyzer_service import analyze_resume, match_job, clear_resume

logger = get_logger(__name__)

router = APIRouter()
health_router = APIRouter()


@health_router.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check():
    return HealthResponse()


@router.post(
    "/analyze",
    response_model=APIResponse,
    summary="Analyze a resume PDF",
    description="Upload a PDF resume to extract skills, experience, gaps, and get an overall quality score.",
    tags=["Resume Analysis"],
)
async def analyze_resume_endpoint(file: UploadFile = File(..., description="Resume PDF file")):
    # Input guardrails: validate file type and size
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise InvalidFileTypeError()

    contents = await file.read()

    if len(contents) > settings.max_file_size_bytes:
        raise FileTooLargeError(settings.MAX_FILE_SIZE_MB)

    logger.info("Analyzing resume: %s (%d bytes)", file.filename, len(contents))
    result: ResumeAnalysisResponse = analyze_resume(contents)

    return APIResponse(status="success", message="Resume analyzed successfully", data=result)


@router.post(
    "/match",
    response_model=APIResponse,
    summary="Match resume against a job description",
    description="Compare the previously uploaded resume against a job description to get a match score and recommendations.",
    tags=["Job Matching"],
)
async def match_job_endpoint(request: JobMatchRequest):
    logger.info("Matching resume against job description (%d chars)", len(request.job_description))
    result: JobMatchResponse = match_job(request.job_description)
    return APIResponse(status="success", message="Job match completed", data=result)


@router.delete(
    "/resume",
    response_model=APIResponse,
    summary="Clear stored resume",
    description="Remove the currently stored resume from memory.",
    tags=["Resume Analysis"],
)
async def clear_resume_endpoint():
    clear_resume()
    return APIResponse(status="success", message="Resume cleared")
