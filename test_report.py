"""Phase 5 test: runs Agent 3 then Agent 4 on hand-written data."""
from agents.matcher import matcher_node
from agents.report_generator import report_generator_node
from state import CVData, Education, Experience, JobData

cv = CVData(
    name="Sara Ben Ali",
    skills=["Python", "Pandas", "NumPy", "Scikit-learn", "PyTorch", "PostgreSQL",
            "Git", "Streamlit", "Linux", "Teamwork", "Communication"],
    experiences=[
        Experience(title="Data Science Intern", company="TechData Tunis", duration_years=0.5),
        Experience(title="Junior Python Developer", company="WebSoft", duration_years=1.0),
    ],
    education=[
        Education(degree="Engineering Degree", institution="ENIT"),
        Education(degree="Bachelor", institution="University of Tunis El Manar"),
    ],
    languages=["Arabic", "French", "English"],
    total_years_experience=1.5,
)

job = JobData(
    title="Data Scientist",
    required_skills=["Python", "Machine Learning", "SQL", "Docker"],
    nice_to_have_skills=["AWS", "NLP", "English"],
    seniority="mid",
    min_years_experience=2.0,
    education_required="Master's or engineering degree in computer science or related field",
)

state = {"cv_data": cv, "job_data": job}
state.update(matcher_node(state))
print("Agent 3 OK, score =", state["match_result"].score)

print("Agent 4: generating the report (the LLM can take 20-60 s)...\n")
out = report_generator_node(state)
print(out.get("report") or out.get("error"))