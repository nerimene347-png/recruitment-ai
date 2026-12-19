"""LangGraph workflow: CV -> Job -> Match -> Report, with error handling."""
from langgraph.graph import END, START, StateGraph

from agents.cv_analyzer import cv_analyzer_node
from agents.job_analyzer import job_analyzer_node
from agents.matcher import matcher_node
from agents.report_generator import report_generator_node
from pdf_parser import extract_text_from_pdf
from state import GraphState


def load_cv_node(state: GraphState) -> dict:
    """Read the CV PDF and put its text in the state (or an error if unreadable)."""
    if state.get("cv_text"):
        return {}
    cv_path = state.get("cv_path")
    if not cv_path:
        return {"error": "No CV file provided."}
    try:
        return {"cv_text": extract_text_from_pdf(cv_path)}
    except ValueError as exc:
        return {"error": str(exc)}


def route_after(state: GraphState) -> str:
    """Conditional edge: stop the graph as soon as a node reported an error."""
    return "stop" if state.get("error") else "continue"


def build_graph():
    """Build and compile the recruitment workflow."""
    graph = StateGraph(GraphState)

    graph.add_node("load_cv", load_cv_node)
    graph.add_node("cv_analyzer", cv_analyzer_node)
    graph.add_node("job_analyzer", job_analyzer_node)
    graph.add_node("matcher", matcher_node)
    graph.add_node("report_generator", report_generator_node)

    graph.add_edge(START, "load_cv")
    graph.add_conditional_edges("load_cv", route_after, {"continue": "cv_analyzer", "stop": END})
    graph.add_conditional_edges("cv_analyzer", route_after, {"continue": "job_analyzer", "stop": END})
    graph.add_conditional_edges("job_analyzer", route_after, {"continue": "matcher", "stop": END})
    graph.add_conditional_edges("matcher", route_after, {"continue": "report_generator", "stop": END})
    graph.add_edge("report_generator", END)

    return graph.compile()


app_graph = build_graph()


def run_pipeline(cv_path: str, job_text: str) -> GraphState:
    """Run the whole pipeline and return the final state (report or error)."""
    return app_graph.invoke({"cv_path": cv_path, "job_text": job_text})