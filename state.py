"""Shared schemas and LangGraph state."""
from typing import List, Optional, TypedDict

from pydantic import BaseModel, Field


class Experience(BaseModel):
    title: str = Field(default="", description="Job title")
    company: str = Field(default="", description="Company name")
    duration_years: float = Field(default=0.0, description="Duration in years")
    description: str = Field(default="", description="Short summary of the work done")


class Education(BaseModel):
    degree: str = Field(default="", description="Degree or diploma")
    institution: str = Field(default="", description="School or university")
    year: str = Field(default="", description="Graduation year if present")


class CVData(BaseModel):
    """Structured data extracted from a CV (Agent 1)."""

    name: str = Field(default="", description="Candidate full name")
    skills: List[str] = Field(default_factory=list, description="Technical and soft skills")
    experiences: List[Experience] = Field(default_factory=list)
    education: List[Education] = Field(default_factory=list)
    languages: List[str] = Field(default_factory=list, description="Spoken languages")
    total_years_experience: float = Field(default=0.0, description="Total years of professional experience")


class JobData(BaseModel):
    """Structured data extracted from a job offer (Agent 2)."""

    title: str = Field(default="", description="Job title")
    required_skills: List[str] = Field(default_factory=list, description="Mandatory skills")
    nice_to_have_skills: List[str] = Field(default_factory=list, description="Optional skills")
    seniority: str = Field(default="", description="junior, mid or senior")
    min_years_experience: float = Field(default=0.0, description="Minimum years of experience required")
    education_required: str = Field(default="", description="Required degree level, if any")
    responsibilities: List[str] = Field(default_factory=list, description="Main responsibilities")


class MatchResult(BaseModel):
    """Result of the comparison between CV and job (Agent 3, used in Phase 4)."""

    score: float = Field(default=0.0, description="Final score from 0 to 100")
    matched_skills: List[str] = Field(default_factory=list)
    partially_matched_skills: List[str] = Field(default_factory=list)
    missing_skills: List[str] = Field(default_factory=list)
    nice_to_have_matched: List[str] = Field(default_factory=list)
    skills_score: float = 0.0
    experience_score: float = 0.0
    education_score: float = 0.0
    justification: str = ""


class GraphState(TypedDict, total=False):
    """State shared by all nodes of the LangGraph workflow."""

    cv_path: str
    job_text: str
    cv_text: str
    cv_data: Optional[CVData]
    job_data: Optional[JobData]
    match_result: Optional[MatchResult]
    report: str
    error: str