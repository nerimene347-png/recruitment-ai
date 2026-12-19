"""Agent 3: skill matcher and scorer (RAG for skill equivalence + deterministic scoring)."""
from typing import Dict, List, Tuple

from rag.retriever import find_similar_skills, get_related, normalize_skill
from state import CVData, GraphState, JobData, MatchResult

# Score weights (sum = 1.0). No gender, age or nationality is used anywhere.
W_SKILLS, W_EXPERIENCE, W_EDUCATION = 0.5, 0.3, 0.2
REQUIRED_SHARE = 0.8        # inside the skills score: required 80%, nice-to-have 20%
PARTIAL_CREDIT = 0.5        # a related skill counts for half a point
SIMILARITY_THRESHOLD = 0.6  # vector search threshold for unknown skills

# Degree levels (keyword -> level)
EDUCATION_LEVELS = {
    "phd": 5, "doctor": 5, "doctorat": 5,
    "master": 4, "msc": 4, "mastère": 4, "engineer": 4, "ingénieur": 4, "ingenieur": 4,
    "bachelor": 3, "licence": 3, "bsc": 3,
    "bts": 2, "dut": 2, "diploma": 2, "diplôme": 2,
}


def _canon(skill: str) -> str:
    """Canonical name from the taxonomy (alias normalization) or the cleaned skill itself."""
    return normalize_skill(skill) or skill.strip()


def _match_skill(job_skill: str, pool: Dict[str, str]) -> Tuple[str, str]:
    """Compare one job skill to the CV skills pool {lowercase: canonical name}.

    Returns (status, label) where status is 'matched', 'partial' or 'missing'.
    """
    canon = _canon(job_skill)
    if canon.lower() in pool:
        return "matched", canon

    known = normalize_skill(job_skill)
    if known:
        # 1) the job skill is related to a CV skill (e.g. Machine Learning <- Scikit-learn)
        for rel in get_related(known):
            if rel.lower() in pool:
                return "partial", f"{canon} (via {pool[rel.lower()]})"
        # 2) a CV skill lists the job skill as related (e.g. SQL <- PostgreSQL)
        for cv_name in pool.values():
            if known in get_related(cv_name):
                return "partial", f"{canon} (via {cv_name})"
    else:
        # Unknown skill: vector search (RAG) for the closest taxonomy skill
        for hit in find_similar_skills(job_skill, k=1):
            if hit["similarity"] >= SIMILARITY_THRESHOLD and hit["name"].lower() in pool:
                return "partial", f"{canon} (similar to {hit['name']})"

    return "missing", canon


def _score_skill_list(skills: List[str], pool: Dict[str, str]) -> Tuple[List[str], List[str], List[str], float]:
    """Return (matched, partial, missing, percentage 0-100) for a list of job skills."""
    matched: List[str] = []
    partial: List[str] = []
    missing: List[str] = []
    for skill in skills:
        status, label = _match_skill(skill, pool)
        {"matched": matched, "partial": partial, "missing": missing}[status].append(label)
    if not skills:
        return matched, partial, missing, 100.0
    points = len(matched) + PARTIAL_CREDIT * len(partial)
    return matched, partial, missing, 100.0 * points / len(skills)


def _experience_score(cv: CVData, job: JobData) -> float:
    """100 if the CV meets the required years, otherwise proportional."""
    if job.min_years_experience <= 0:
        return 100.0
    return min(cv.total_years_experience / job.min_years_experience, 1.0) * 100.0


def _level_of(text: str) -> List[int]:
    """All degree levels found in a text."""
    lowered = text.lower()
    return [lvl for key, lvl in EDUCATION_LEVELS.items() if key in lowered]


def _education_score(cv: CVData, job: JobData) -> float:
    """Compare the best CV degree level to the required level ('X or Y' = the lowest accepted)."""
    required_levels = _level_of(job.education_required)
    if not required_levels:
        return 100.0  # no degree requirement
    required = min(required_levels)
    cv_levels = [lvl for edu in cv.education for lvl in _level_of(edu.degree)]
    if not cv_levels:
        return 0.0
    return min(max(cv_levels) / required, 1.0) * 100.0


def matcher_node(state: GraphState) -> dict:
    """Compute the matching result. Returns {'match_result': ...} or {'error': ...}."""
    cv = state.get("cv_data")
    job = state.get("job_data")
    if cv is None or job is None:
        return {"error": "Agent 3: CV data or job data is missing."}

    try:
        # CV skills pool: skills + spoken languages, normalized through the taxonomy
        pool: Dict[str, str] = {}
        for item in list(cv.skills) + list(cv.languages):
            canon = _canon(item)
            pool[canon.lower()] = canon

        req_matched, req_partial, req_missing, req_pct = _score_skill_list(job.required_skills, pool)
        nice_matched, nice_partial, _nice_missing, nice_pct = _score_skill_list(job.nice_to_have_skills, pool)

        if job.nice_to_have_skills:
            skills_score = REQUIRED_SHARE * req_pct + (1 - REQUIRED_SHARE) * nice_pct
        else:
            skills_score = req_pct

        experience_score = _experience_score(cv, job)
        education_score = _education_score(cv, job)
        total = W_SKILLS * skills_score + W_EXPERIENCE * experience_score + W_EDUCATION * education_score

        justification = (
            f"Required skills: {len(req_matched)} matched, {len(req_partial)} partial, "
            f"{len(req_missing)} missing out of {len(job.required_skills)}. "
            f"Experience: {cv.total_years_experience:g} year(s) vs {job.min_years_experience:g} required. "
            f"Weights: skills {int(W_SKILLS * 100)}%, experience {int(W_EXPERIENCE * 100)}%, "
            f"education {int(W_EDUCATION * 100)}%."
        )

        result = MatchResult(
            score=round(total, 1),
            matched_skills=req_matched,
            partially_matched_skills=req_partial,
            missing_skills=req_missing,
            nice_to_have_matched=nice_matched + nice_partial,
            skills_score=round(skills_score, 1),
            experience_score=round(experience_score, 1),
            education_score=round(education_score, 1),
            justification=justification,
        )
        return {"match_result": result}
    except Exception as exc:
        return {"error": f"Agent 3 (matcher) failed: {exc}"}