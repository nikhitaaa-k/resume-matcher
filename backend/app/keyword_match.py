import sys

from skills import extract_skills, load_text


def keyword_match(resume_text, job_text):
    """Compare a resume to a job posting using skill keywords."""
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_text))

    matched = sorted(job_skills & resume_skills)
    missing = sorted(job_skills - resume_skills)
    extra = sorted(resume_skills - job_skills)

    score = len(matched) / len(job_skills) if job_skills else 0.0

    return {
        "score": round(score * 100),
        "matched": matched,
        "missing": missing,
        "extra": extra,
    }


if __name__ == "__main__":
    resume_text = load_text(sys.argv[1])
    job_text = load_text(sys.argv[2])
    result = keyword_match(resume_text, job_text)

    print("Match score:", result["score"], "%")
    print("Matched:", result["matched"])
    print("Missing:", result["missing"])
    print("Extra skills on resume:", result["extra"])