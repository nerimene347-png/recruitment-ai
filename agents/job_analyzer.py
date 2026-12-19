"""Agent 2: job offer analyzer."""
from llm import get_llm
from prompts import JOB_ANALYZER_PROMPT
from state import GraphState, JobData


def job_analyzer_node(state: GraphState) -> dict:
    """Extract structured data from the job offer. Returns {'job_data': ...} or {'error': ...}."""
    job_text = state.get("job_text", "").strip()
    if not job_text:
        return {"error": "Agent 2: the job offer text is empty."}

    try:
        llm = get_llm().with_structured_output(JobData)
        result = llm.invoke([("system", JOB_ANALYZER_PROMPT), ("human", job_text)])
        if result is None:
            raise ValueError("The model returned no structured output.")
        if isinstance(result, dict):
            result = JobData(**result)
        return {"job_data": result}
    except Exception as exc:
        return {"error": f"Agent 2 (job analyzer) failed: {exc}"}