import re


DATA_ANALYST = {
    "sql",
    "power bi",
    "tableau",
    "excel",
    "pandas",
    "numpy",
    "python",
    "statistics",
    "data analysis",
    "data analytics",
    "visualization",
    "machine learning"
}

FULL_STACK = {
    "html",
    "css",
    "javascript",
    "react",
    "node",
    "node.js",
    "express",
    "mongodb",
    "mysql",
    "api",
    "rest",
    "next.js",
    "bootstrap"
}


def detect_role(skills):

    skills = [skill.lower().strip() for skill in skills]

    data_score = 0
    fullstack_score = 0

    for skill in skills:

        if skill in DATA_ANALYST:
            data_score += 1

        if skill in FULL_STACK:
            fullstack_score += 1

    if data_score >= fullstack_score and data_score > 0:
        return "Data Analyst"

    elif fullstack_score > data_score:
        return "Full Stack Developer"

    return "General"


if __name__ == "__main__":

    sample = [
        "Python",
        "SQL",
        "Power BI",
        "Excel"
    ]

    role = detect_role(sample)

    print("\nDetected Role :", role)