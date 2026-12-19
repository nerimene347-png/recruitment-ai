"""Creates a sample CV (PDF) and a sample job offer (txt) for testing."""
import pymupdf          # remplace: import fitz

CV_TEXT = """Sara Ben Ali
Data Science Student | Tunis, Tunisia
Email: sara.benali@example.com

PROFILE
Final-year engineering student passionate about machine learning and data analysis.

SKILLS
Python, Pandas, NumPy, Scikit-learn, PyTorch, PostgreSQL, Git, Streamlit, Linux,
Teamwork, Communication

EXPERIENCE
Data Science Intern - TechData Tunis (6 months, 2025)
- Built a customer churn prediction model with Scikit-learn.
- Cleaned and analyzed datasets with Pandas and PostgreSQL.

Junior Python Developer - WebSoft (1 year, 2024)
- Developed REST APIs and automated reports in Python.

EDUCATION
Engineering Degree in Computer Science - ENIT, 2026
Bachelor in Computer Science - University of Tunis El Manar, 2023

LANGUAGES
Arabic (native), French (fluent), English (professional)
"""

JOB_TEXT = """Data Scientist - Fintech Startup

We are looking for a Data Scientist to join our AI team.

Responsibilities:
- Build and deploy machine learning models for credit scoring.
- Analyze large datasets and present insights to the business.
- Work with engineers to put models in production.

Requirements:
- 2+ years of experience in data science or a similar role.
- Strong skills in Python, Machine Learning and SQL.
- Experience with Docker.
- Master's or engineering degree in computer science or related field.

Nice to have:
- Experience with AWS.
- Knowledge of NLP.
- Fluent English.
"""

doc = pymupdf.open()    # remplace: fitz.open()
page = doc.new_page()
page.insert_textbox(pymupdf.Rect(50, 50, 545, 800), CV_TEXT, fontsize=10, fontname="helv")
doc.save("data/cvs/sample_cv.pdf")
doc.close()

with open("data/jobs/job_data_scientist.txt", "w", encoding="utf-8") as f:
    f.write(JOB_TEXT)

print("Created: data/cvs/sample_cv.pdf and data/jobs/job_data_scientist.txt")