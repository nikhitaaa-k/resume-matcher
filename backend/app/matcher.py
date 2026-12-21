import sys

from skills import load_text
from keyword_match import keyword_match
from embedding_match import embedding_match

# Chosen from eval/tune.py: 0.35 performed worst, 0.40 held up on both test sets
EVIDENCE_THRESHOLD = 0.40   # a job line counts as "covered" at or above this similarity
KEYWORD_WEIGHT = 0.4
EMBEDDING_WEIGHT = 0.6


def combined_match(resume_text, job_text):
    kw = keyword_match(resume_text, job_text)
    avg_sim, details = embedding_match(resume_text, job_text)

    covered = [d for d in details if d[0] >= EVIDENCE_THRESHOLD]
    uncovered = [d for d in details if d[0] < EVIDENCE_THRESHOLD]
    coverage = len(covered) / len(details) if details else 0.0

    final = KEYWORD_WEIGHT * kw["score"] + EMBEDDING_WEIGHT * coverage * 100

    return {
        "final_score": round(final),
        "keyword_score": kw["score"],
        "coverage_score": round(coverage * 100),
        "matched_skills": kw["matched"],
        "missing_skills": kw["missing"],
        "covered_lines": covered,
        "uncovered_lines": uncovered,
    }


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")
    r = combined_match(load_text(sys.argv[1]), load_text(sys.argv[2]))

    print(f"FINAL MATCH SCORE: {r['final_score']}%")
    print(f"  keyword score:  {r['keyword_score']}%")
    print(f"  coverage score: {r['coverage_score']}% of job requirements have supporting evidence")

    print("\nSkills you have:   ", r["matched_skills"])
    print("Skills not found:  ", r["missing_skills"])

    print("\nJob lines with NO strong evidence on your resume:")
    for sim, job_line, _ in r["uncovered_lines"][:5]:
        print(f"  ({sim:.2f}) {job_line[:100]}")