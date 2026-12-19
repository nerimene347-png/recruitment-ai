"""Agent 4: report generator (Python builds the facts, the LLM writes the commentary)."""
import re
from typing import List, Tuple

from llm import get_llm
from prompts import REPORT_WRITER_PROMPT
from state import CVData, GraphState, JobData, MatchResult

HIRE_THRESHOLD = 75.0
INTERVIEW_THRESHOLD = 50.0

FAIRNESS_NOTE = (
    "This report is based only on skills, experience and education. "
    "Gender, age, nationality and other personal characteristics are never used in the analysis. "
    "The score is a decision-support tool and does not replace a human recruiter."
)


def get_recommendation(score: float) -> str:
    """Fixed rule: Hire (>=75), Interview (50-74), Reject (<50)."""
    if score >= HIRE_THRESHOLD:
        return "Hire"
    if score >= INTERVIEW_THRESHOLD:
        return "Interview"
    return "Reject"


def _bullets(items: List[str], empty: str = "None") -> str:
    """Markdown bullet list, or a fallback text if the list is empty."""
    return "\n".join(f"- {i}" for i in items) if items else f"- {empty}"


def _split_commentary(text: str) -> Tuple[str, str]:
    """Split the LLM text into (summary, advice), tolerant to bold markers and missing colons."""
    cleaned = text.replace("**", "")
    match = re.search(r"ADVICE\s*:?", cleaned, flags=re.IGNORECASE)
    summary_part = cleaned[: match.start()] if match else cleaned
    advice_part = cleaned[match.end():] if match else ""

    summary = re.sub(r"^\s*SUMMARY\s*:?", "", summary_part, flags=re.IGNORECASE).strip()

    bullets = []
    for line in advice_part.splitlines():
        line = re.sub(r"^[\s\*\-•]+", "", line).strip()
        if line:
            bullets.append(f"- {line}")
    return summary, "\n".join(bullets)


def _llm_commentary(cv: CVData, job: JobData, match: MatchResult, recommendation: str) -> Tuple[str, str]:
    """Ask the LLM for (summary, advice). Falls back to a plain text if the LLM fails."""
    facts = (
        f"Candidate: {cv.name}\nJob: {job.title}\n"
        f"Score: {match.score}/100 (recommendation: {recommendation})\n"
        f"Matched required skills: {match.matched_skills}\n"
        f"Partially matched: {match.partially_matched_skills}\n"
        f"Missing required skills: {match.missing_skills}\n"
        f"Nice-to-have matched: {match.nice_to_have_matched}\n"
        f"Experience: {cv.total_years_experience:g} years (required {job.min_years_experience:g})\n"
        f"Skills score: {match.skills_score}, experience score: {match.experience_score}, "
        f"education score: {match.education_score}"
    )
    try:
        response = get_llm(temperature=0.2).invoke([("system", REPORT_WRITER_PROMPT), ("human", facts)])
        text = response.content if isinstance(response.content, str) else str(response.content)
        summary, advice = _split_commentary(text)
        if not summary:
            raise ValueError("empty summary")
        return summary, advice or "- No specific advice generated."
    except Exception:
        summary = (
            f"{cv.name or 'The candidate'} obtains a score of {match.score}/100 for the position "
            f"{job.title or 'offered'}. The recommendation is: {recommendation}."
        )
        return summary, "- Review the missing skills during the interview."


def report_generator_node(state: GraphState) -> dict:
    """Build the Markdown report. Returns {'report': ...} or {'error': ...}."""
    cv = state.get("cv_data")
    job = state.get("job_data")
    match = state.get("match_result")
    if cv is None or job is None or match is None:
        return {"error": "Agent 4: CV data, job data or match result is missing."}

    try:
        recommendation = get_recommendation(match.score)
        summary, advice = _llm_commentary(cv, job, match, recommendation)

        report = f"""# Matching Report: {cv.name or 'Candidate'} / {job.title or 'Job offer'}

## Score: {match.score} / 100 — Recommendation: **{recommendation}**

## Summary
{summary}

## Score breakdown
| Criterion | Weight | Score |
|---|---|---|
| Skills | 50% | {match.skills_score} / 100 |
| Experience | 30% | {match.experience_score} / 100 |
| Education | 20% | {match.education_score} / 100 |

## Skills analysis
**Required skills matched**
{_bullets(match.matched_skills)}

**Required skills partially matched (related skills)**
{_bullets(match.partially_matched_skills)}

**Required skills missing**
{_bullets(match.missing_skills)}

**Nice-to-have skills matched**
{_bullets(match.nice_to_have_matched)}

## Strengths and gaps
- **Strengths:** {', '.join(match.matched_skills + match.partially_matched_skills) or 'None identified'}
- **Gaps:** {', '.join(match.missing_skills) or 'None identified'}
- **Experience:** {cv.total_years_experience:g} year(s) vs {job.min_years_experience:g} required

## Advice
{advice}

## Fairness note
{FAIRNESS_NOTE}
"""
        return {"report": report}
    except Exception as exc:
        return {"error": f"Agent 4 (report generator) failed: {exc}"}