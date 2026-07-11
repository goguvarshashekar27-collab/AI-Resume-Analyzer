import re

# Common technical skills
SKILLS_DATABASE = [
    "python", "java", "c", "c++", "sql", "mysql",
    "html", "css", "javascript", "react",
    "node.js", "git", "github", "docker",
    "aws", "azure", "mongodb", "streamlit",
    "flask", "django", "power bi",
    "machine learning", "data structures",
    "oop", "communication", "problem solving"
]


def extract_skills(text):
    """
    Extract matching skills from a given text.
    """

    text = text.lower()

    found_skills = []

    for skill in SKILLS_DATABASE:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def compare_skills(resume_text, job_description):

    resume_skills = set(extract_skills(resume_text))

    job_skills = set(extract_skills(job_description))

    matched = sorted(resume_skills & job_skills)

    missing = sorted(job_skills - resume_skills)

    return matched, missing