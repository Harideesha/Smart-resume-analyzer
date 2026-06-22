"""
Business logic layer — orchestrates PDF parsing, prompt assembly, and LLM invocation.
"""

from app.core.logging import get_logger
from app.core.exceptions import EmptyInputError
from app.models.schemas import ResumeAnalysisResponse, JobMatchResponse
from app.services.pdf_service import extract_text_from_pdf
from app.services.llm_service import invoke_llm
from app.prompts.resume_prompts import RESUME_ANALYSIS_SYSTEM, RESUME_ANALYSIS_USER
from app.prompts.match_prompts import JOB_MATCH_SYSTEM, JOB_MATCH_USER

logger = get_logger(__name__)

# In-memory store for the last analyzed resume (per-session in production, simplified here)
_resume_store: dict[str, str] = {}
CURRENT_RESUME_KEY = "current_resume_text"


def analyze_resume(file_bytes: bytes) -> ResumeAnalysisResponse:
    """Extract text from PDF, send to LLM, return structured analysis."""
    resume_text = extract_text_from_pdf(file_bytes)

    # Store for subsequent job matching
    _resume_store[CURRENT_RESUME_KEY] = resume_text

    user_prompt = RESUME_ANALYSIS_USER.format(resume_text=resume_text)
    result = invoke_llm(RESUME_ANALYSIS_SYSTEM, user_prompt)

    logger.info("Resume analysis completed | score=%s", result.get("overall_score"))
    return ResumeAnalysisResponse(**result)


def match_job(job_description: str) -> JobMatchResponse:
    """Match the stored resume against a job description."""
    resume_text = _resume_store.get(CURRENT_RESUME_KEY)
    if not resume_text:
        raise EmptyInputError("resume — please upload and analyze a resume first")

    if not job_description.strip():
        raise EmptyInputError("job_description")

    user_prompt = JOB_MATCH_USER.format(resume_text=resume_text, job_description=job_description)
    result = invoke_llm(JOB_MATCH_SYSTEM, user_prompt)

    logger.info("Job match completed | score=%s", result.get("match_score"))
    return JobMatchResponse(**result)


def get_stored_resume_text() -> str | None:
    """Return the currently stored resume text, if any."""
    return _resume_store.get(CURRENT_RESUME_KEY)


def clear_resume():
    """Clear the stored resume."""
    _resume_store.pop(CURRENT_RESUME_KEY, None)
