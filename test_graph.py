"""Phase 6 test: error handling (fast), then the full pipeline on the sample data."""
from graph import app_graph, run_pipeline

# Test 1: unreadable PDF -> the graph must stop with a clear message (no LLM call)
print("TEST 1: non-existent PDF")
result = run_pipeline("data/cvs/does_not_exist.pdf", "Some job offer text")
print("   error  :", result.get("error"))
print("   report :", result.get("report"))
print()

# Test 2: full pipeline on the sample CV and job offer
print("TEST 2: full pipeline (can take 1-3 minutes on CPU)...")
with open("data/jobs/job_data_scientist.txt", encoding="utf-8") as f:
    job_text = f.read()

result = run_pipeline("data/cvs/sample_cv.pdf", job_text)
if result.get("error"):
    print("ERROR:", result["error"])
else:
    print(result["report"])

# Mermaid diagram of the graph (copy it into the README)
print("\n--- MERMAID DIAGRAM ---")
print(app_graph.get_graph().draw_mermaid())