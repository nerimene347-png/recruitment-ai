"""Agent 1: CV analyzer."""
from llm import get_llm
from prompts import CV_ANALYZER_PROMPT
from state import CVData, GraphState


def cv_analyzer_node(state: GraphState) -> dict:
    """Extract structured data from the CV text. Returns {'cv_data': ...} or {'error': ...}."""
    cv_text = state.get("cv_text", "").strip()
    if not cv_text:
        return {"error": "Agent 1: the CV text is empty."}

    try:
        llm = get_llm().with_structured_output(CVData)
        result = llm.invoke([("system", CV_ANALYZER_PROMPT), ("human", cv_text)])
        if result is None:
            raise ValueError("The model returned no structured output.")
        if isinstance(result, dict):
            result = CVData(**result)
        return {"cv_data": result}
    except Exception as exc:
        return {"error": f"Agent 1 (CV analyzer) failed: {exc}"}