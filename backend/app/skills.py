import re
import sys

from parser import extract_text

# canonical skill name -> alternative spellings people use
SKILLS = {
    "python": ["python"],
    "java": ["java"],
    "c++": ["c++"],
    "sql": ["sql"],
    "mysql": ["mysql"],
    "postgresql": ["postgresql", "postgres"],
    "mongodb": ["mongodb"],
    "html": ["html", "html5"],
    "css": ["css", "css3"],
    "javascript": ["javascript", "js"],
    "react": ["react", "reactjs", "react.js"],
    "node.js": ["node.js", "nodejs", "node"],
    "flask": ["flask"],
    "django": ["django"],
    "fastapi": ["fastapi"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "matplotlib": ["matplotlib"],
    "seaborn": ["seaborn"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "nlp": ["nlp", "natural language processing"],
    "data analysis": ["data analysis", "data analytics"],
    "data visualization": ["data visualization", "data visualisation"],
    "eda": ["eda", "exploratory data analysis"],
    "statistics": ["statistics"],
    "power bi": ["power bi", "powerbi"],
    "tableau": ["tableau"],
    "excel": ["excel"],
    "git": ["git"],
    "github": ["github"],
    "docker": ["docker"],
    "aws": ["aws"],
    "linux": ["linux"],
    "rest api": ["rest api", "restful", "rest apis"],
    "oop": ["oop", "object-oriented", "object oriented"],
    "data structures": ["data structures", "dsa"],
    "algorithms": ["algorithms"],
    "streamlit": ["streamlit"],
    "ai": ["ai", "artificial intelligence"],
    "automation": ["automation", "automations", "automate", "automated"],
    "workflow": ["workflow", "workflows"],
    "ai tools": ["ai tools", "ai tool"],
    "documentation": ["documentation", "document", "documenting"],
    "reporting": ["reporting", "reports"],
    "research": ["research"],
    "communication": ["communication"],
    "data science": ["data science"],
    "problem solving": ["problem solving", "problem-solving"],
}


def extract_skills(text):
    """Return a sorted list of known skills found in the text."""
    text = text.lower()
    found = set()
    for skill, aliases in SKILLS.items():
        for alias in aliases:
            # the lookarounds stop "java" from matching inside "javascript"
            pattern = r"(?<![a-z0-9+#])" + re.escape(alias) + r"(?![a-z0-9+#])"
            if re.search(pattern, text):
                found.add(skill)
                break
    return sorted(found)


def load_text(path):
    """Read a PDF or a plain text file and return its text."""
    if path.lower().endswith(".pdf"):
        return extract_text(path)
    with open(path, encoding="utf-8", errors="ignore") as f:
        return f.read()


if __name__ == "__main__":
    skills = extract_skills(load_text(sys.argv[1]))
    print(len(skills), "skills found:")
    print(skills)