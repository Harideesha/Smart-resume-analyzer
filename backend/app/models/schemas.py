"""Pydantic schemas — typed contracts for API requests and responses."""

from pydantic import BaseModel, Field


# ── Resume Analysis ──────────────────────────────────────────────

class SkillDetail(BaseModel):
    name: str = Field(..., description="Skill name")
    category: str = Field(..., description="Category: technical, soft, tool, certification")
    proficiency: str = Field(..., description="Estimated level: beginner, intermediate, advanced, expert")


class ExperienceEntry(BaseModel):
    role: str = Field(..., description="Job title or role")
    company: str = Field(default="", description="Company name if available")
    duration: str = Field(default="", description="Duration or date range")
    highlights: list[str] = Field(default_factory=list, description="Key achievements")


class GapAnalysis(BaseModel):
    area: str = Field(..., description="Area where a gap exists")
    severity: str = Field(..., description="low, medium, high")
    suggestion: str = Field(..., description="Actionable recommendation")


class ResumeAnalysisResponse(BaseModel):
    summary: str = Field(..., description="Professional summary of the candidate")
    skills: list[SkillDetail] = Field(default_factory=list)
    experience: list[ExperienceEntry] = Field(default_factory=list)
    education: list[str] = Field(default_factory=list)
    gaps: list[GapAnalysis] = Field(default_factory=list)
    overall_score: int = Field(..., ge=0, le=100, description="Overall resume quality score")
    strengths: list[str] = Field(default_factory=list)
    improvements: list[str] = Field(default_factory=list)


# ── Job Match ────────────────────────────────────────────────────

class JobMatchRequest(BaseModel):
    job_description: str = Field(..., min_length=20, max_length=10000, description="Job description text")


class KeywordMatch(BaseModel):
    keyword: str
    found: bool
    context: str = Field(default="", description="Where it was found or suggestion to add it")


class JobMatchResponse(BaseModel):
    match_score: int = Field(..., ge=0, le=100, description="How well the resume matches the JD")
    matched_skills: list[str] = Field(default_factory=list)
    missing_skills: list[str] = Field(default_factory=list)
    keyword_analysis: list[KeywordMatch] = Field(default_factory=list)
    recommendations: list[str] = Field(default_factory=list)
    summary: str = Field(..., description="Brief match assessment")
    ats_tips: list[str] = Field(default_factory=list, description="ATS optimization suggestions")


# ── Common API Envelope ──────────────────────────────────────────

class APIResponse(BaseModel):
    status: str = Field(default="success")
    message: str = Field(default="")
    data: dict | ResumeAnalysisResponse | JobMatchResponse | None = None


class HealthResponse(BaseModel):
    status: str = "healthy"
    service: str = "smart-resume-analyzer"
    version: str = "1.0.0"
