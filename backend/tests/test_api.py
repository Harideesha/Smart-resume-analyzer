"""
Integration tests for the Smart Resume Analyzer API.
Run from: c:\Users\harid\Downloads\Projects\smar-analyzer\backend
Command:  pytest tests/ -v
"""

import io
import pytest
from starlette.testclient import TestClient
from main import app

client = TestClient(app)


# ── Health ────────────────────────────────────────────────────────

def test_health_returns_healthy():
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "healthy"
    assert body["service"] == "smart-resume-analyzer"


# ── Resume Analysis ───────────────────────────────────────────────

def test_analyze_rejects_non_pdf_file():
    """Only PDF files are accepted — .docx should return 415."""
    response = client.post(
        "/api/v1/analyze",
        files={"file": ("resume.docx", io.BytesIO(b"Word document content"), "application/msword")},
    )
    assert response.status_code == 415


def test_analyze_rejects_txt_file():
    """Plain text files should return 415."""
    response = client.post(
        "/api/v1/analyze",
        files={"file": ("resume.txt", io.BytesIO(b"Name: John\nSkills: Python"), "text/plain")},
    )
    assert response.status_code == 415


def test_analyze_rejects_oversized_file():
    """File over 5MB limit should return 413."""
    big_content = b"%PDF-1.4 " + b"X" * (6 * 1024 * 1024)
    response = client.post(
        "/api/v1/analyze",
        files={"file": ("big_resume.pdf", io.BytesIO(big_content), "application/pdf")},
    )
    assert response.status_code == 413


def test_analyze_invalid_pdf_content():
    """A file with .pdf extension but garbage content should return 422."""
    fake_pdf = b"This is not a PDF"
    response = client.post(
        "/api/v1/analyze",
        files={"file": ("resume.pdf", io.BytesIO(fake_pdf), "application/pdf")},
    )
    assert response.status_code == 422


def test_analyze_requires_file():
    """Calling /analyze with no file should return 422 (missing required field)."""
    response = client.post("/api/v1/analyze")
    assert response.status_code == 422


# ── Job Match ─────────────────────────────────────────────────────

def test_match_without_prior_resume_returns_400():
    """
    Calling /match without first uploading a resume should return 400.
    The service raises EmptyInputError when no resume is in memory.
    First clear any leftover state.
    """
    # Clear any resume from previous test runs
    client.delete("/api/v1/resume")

    response = client.post(
        "/api/v1/match",
        json={"job_description": "We are looking for a Python developer with 3 years experience in FastAPI and PostgreSQL."},
    )
    assert response.status_code == 400


def test_match_rejects_short_job_description():
    """Job description under 20 chars should fail Pydantic validation."""
    response = client.post(
        "/api/v1/match",
        json={"job_description": "Short"},
    )
    assert response.status_code == 422


def test_match_rejects_empty_job_description():
    """Empty job_description should fail Pydantic validation."""
    response = client.post(
        "/api/v1/match",
        json={"job_description": ""},
    )
    assert response.status_code == 422


def test_match_requires_job_description_field():
    """Missing job_description field entirely should return 422."""
    response = client.post("/api/v1/match", json={})
    assert response.status_code == 422


# ── Clear Resume ──────────────────────────────────────────────────

def test_clear_resume_returns_success():
    """DELETE /resume should always return 200 success."""
    response = client.delete("/api/v1/resume")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "success"


def test_clear_resume_idempotent():
    """Deleting twice should still return 200 — clearing empty state is fine."""
    client.delete("/api/v1/resume")
    response = client.delete("/api/v1/resume")
    assert response.status_code == 200
