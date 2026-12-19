"""Small skills knowledge base: canonical name, category, aliases, related skills."""
from typing import Dict, List, TypedDict


class SkillEntry(TypedDict):
    name: str
    category: str
    aliases: List[str]
    related: List[str]


def _s(name: str, category: str, aliases: List[str], related: List[str]) -> SkillEntry:
    return {"name": name, "category": category, "aliases": aliases, "related": related}


SKILLS: List[SkillEntry] = [
    # Programming
    _s("Python", "programming", ["python3", "py"], ["Pandas", "NumPy", "Django", "Flask", "FastAPI"]),
    _s("JavaScript", "programming", ["js", "ecmascript"], ["TypeScript", "React", "Node.js"]),
    _s("TypeScript", "programming", ["ts"], ["JavaScript", "React"]),
    _s("Java", "programming", ["java se", "java ee"], ["Spring Boot"]),
    # AI / Data
    _s("Machine Learning", "ai", ["ml", "apprentissage automatique", "machine-learning"],
       ["Deep Learning", "Scikit-learn", "Data Science", "PyTorch", "TensorFlow"]),
    _s("Deep Learning", "ai", ["dl", "neural networks", "reseaux de neurones", "réseaux de neurones"],
       ["PyTorch", "TensorFlow", "Machine Learning", "NLP", "Computer Vision"]),
    _s("Data Science", "ai", ["science des données", "data scientist"],
       ["Machine Learning", "Pandas", "Statistics", "Data Analysis"]),
    _s("Data Analysis", "ai", ["analyse de données", "data analytics"],
       ["Pandas", "SQL", "Power BI", "Excel", "Statistics"]),
    _s("Statistics", "ai", ["statistiques", "statistical analysis"],
       ["Data Science", "Data Analysis", "Machine Learning"]),
    _s("NLP", "ai", ["natural language processing", "traitement du langage naturel", "tal"],
       ["Deep Learning", "LLM", "Machine Learning"]),
    _s("LLM", "ai", ["llms", "large language models", "gpt", "ia générative", "generative ai"],
       ["NLP", "LangChain", "RAG"]),
    _s("RAG", "ai", ["retrieval augmented generation", "retrieval-augmented generation"],
       ["LLM", "LangChain", "NLP"]),
    _s("LangChain", "ai", ["langgraph", "lang chain"], ["LLM", "RAG", "Python"]),
    _s("Computer Vision", "ai", ["vision par ordinateur", "opencv", "image processing"],
       ["Deep Learning", "PyTorch", "TensorFlow"]),
    _s("Pandas", "ai", ["pandas library"], ["Python", "NumPy", "Data Analysis"]),
    _s("NumPy", "ai", ["numpy library"], ["Python", "Pandas"]),
    _s("Scikit-learn", "ai", ["sklearn", "scikit learn"], ["Machine Learning", "Python"]),
    _s("PyTorch", "ai", ["torch"], ["Deep Learning", "Machine Learning", "TensorFlow"]),
    _s("TensorFlow", "ai", ["tf", "keras"], ["Deep Learning", "Machine Learning", "PyTorch"]),
    # Databases
    _s("SQL", "database", ["structured query language", "requêtes sql", "sql queries"],
       ["PostgreSQL", "MySQL", "Data Analysis"]),
    _s("PostgreSQL", "database", ["postgres", "psql"], ["SQL", "MySQL"]),
    _s("MySQL", "database", ["mariadb"], ["SQL", "PostgreSQL"]),
    _s("MongoDB", "database", ["mongo", "nosql"], ["SQL", "PostgreSQL"]),
    # DevOps / Cloud
    _s("Docker", "devops", ["containers", "conteneurs", "containerization"],
       ["Kubernetes", "DevOps", "CI/CD"]),
    _s("Kubernetes", "devops", ["k8s"], ["Docker", "DevOps", "Cloud"]),
    _s("Git", "devops", ["github", "gitlab", "version control"], ["CI/CD"]),
    _s("CI/CD", "devops", ["continuous integration", "jenkins", "github actions"],
       ["Docker", "Git", "DevOps"]),
    _s("DevOps", "devops", ["dev ops"], ["Docker", "Kubernetes", "CI/CD", "Linux"]),
    _s("Linux", "devops", ["unix", "bash", "shell scripting"], ["DevOps"]),
    _s("AWS", "cloud", ["amazon web services", "ec2", "s3"], ["Cloud", "Azure", "GCP"]),
    _s("Azure", "cloud", ["microsoft azure"], ["Cloud", "AWS", "GCP"]),
    _s("GCP", "cloud", ["google cloud", "google cloud platform"], ["Cloud", "AWS", "Azure"]),
    _s("Cloud", "cloud", ["cloud computing"], ["AWS", "Azure", "GCP"]),
    # Web / Backend
    _s("React", "web", ["reactjs", "react.js"], ["JavaScript", "TypeScript"]),
    _s("Node.js", "web", ["nodejs", "node", "express"], ["JavaScript", "REST API"]),
    _s("Spring Boot", "web", ["spring"], ["Java", "REST API"]),
    _s("Django", "web", ["django framework"], ["Python", "REST API"]),
    _s("Flask", "web", ["flask framework"], ["Python", "REST API"]),
    _s("FastAPI", "web", ["fast api"], ["Python", "REST API"]),
    _s("REST API", "web", ["rest", "restful", "api rest", "web services", "apis"],
       ["FastAPI", "Flask", "Django", "Node.js"]),
    _s("Streamlit", "web", ["streamlit apps"], ["Python", "Data Science"]),
    # Tools / BI
    _s("Power BI", "bi", ["powerbi", "power-bi"], ["Data Analysis", "Excel", "SQL"]),
    _s("Excel", "bi", ["microsoft excel", "ms excel"], ["Data Analysis", "Power BI"]),
    # Soft skills
    _s("Agile", "soft", ["scrum", "kanban", "méthodes agiles", "agile methodologies"], ["Teamwork"]),
    _s("Teamwork", "soft", ["team player", "travail en équipe", "collaboration"], ["Communication", "Agile"]),
    _s("Communication", "soft", ["communication skills", "excellent communication"], ["Teamwork"]),
]

SKILLS_BY_NAME: Dict[str, SkillEntry] = {s["name"]: s for s in SKILLS}