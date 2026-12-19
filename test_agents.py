"""Phase 2 test: runs Agent 1 and Agent 2 alone and prints their JSON."""
from agents.cv_analyzer import cv_analyzer_node
from agents.job_analyzer import job_analyzer_node
from pdf_parser import extract_text_from_pdf

CV_PATH = "data/cvs/sample_cv.pdf"          # you can replace it with your own CV
JOB_PATH = "data/jobs/job_data_scientist.txt"

print("1) Reading the CV PDF...")
cv_text = extract_text_from_pdf(CV_PATH)
print(f"   OK ({len(cv_text)} characters)\n")

print("2) Agent 1: analyzing the CV (can take 30-90 s on CPU)...")
out1 = cv_analyzer_node({"cv_text": cv_text})
if "error" in out1:
    print("   ERROR:", out1["error"])
else:
    print(out1["cv_data"].model_dump_json(indent=2))

print("\n3) Agent 2: analyzing the job offer...")
with open(JOB_PATH, encoding="utf-8") as f:
    job_text = f.read()
out2 = job_analyzer_node({"job_text": job_text})
if "error" in out2:
    print("   ERROR:", out2["error"])
else:
    print(out2["job_data"].model_dump_json(indent=2))