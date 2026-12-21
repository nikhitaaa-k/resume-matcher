import re
import sys

from sentence_transformers import SentenceTransformer, util

from skills import load_text

model = SentenceTransformer("all-MiniLM-L6-v2")

NOISE_WORDS = [
    "pay:", "per month", "salary", "working days", "timings", "location",
    "duration", "hr@", "submit your resume", "application process",
    "application question", "comfortable", "opportunit", "benefits",
]


def is_header(line):
    """Section titles like 'Key Responsibilities:' or '2. AI Research and Tool Evaluation'."""
    if line.endswith(":"):
        return True
    return bool(re.match(r"^\d+\.\s", line)) and len(line) < 60


def split_chunks(text, min_len=25, drop_noise=False):
    """Split text into lines, drop very short ones, optionally drop logistics, headers and benefits."""
    parts = re.split(r"\n+", text)
    chunks = [p.strip() for p in parts if len(p.strip()) >= min_len]
    if drop_noise:
        chunks = [
            c for c in chunks
            if not c.endswith("?")
            and not is_header(c)
            and not any(w in c.lower() for w in NOISE_WORDS)
        ]
    return chunks


def embedding_match(resume_text, job_text):
    """For each job line, find the closest resume line by meaning."""
    resume_chunks = split_chunks(resume_text)
    job_chunks = split_chunks(job_text, drop_noise=True)

    resume_emb = model.encode(resume_chunks, convert_to_tensor=True)
    job_emb = model.encode(job_chunks, convert_to_tensor=True)

    sims = util.cos_sim(job_emb, resume_emb)  # rows = job lines, columns = resume lines
    best, best_idx = sims.max(dim=1)

    details = []
    for i, job_line in enumerate(job_chunks):
        details.append((best[i].item(), job_line, resume_chunks[best_idx[i].item()]))
    details.sort(reverse=True)

    return best.mean().item(), details


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")
    resume_text = load_text(sys.argv[1])
    job_text = load_text(sys.argv[2])
    score, details = embedding_match(resume_text, job_text)

    print("Average similarity:", round(score, 3))

    print("\nStrongest matches (job line -> your resume line):")
    for sim, job_line, resume_line in details[:3]:
        print(f"  {sim:.2f} | {job_line[:90]}")
        print(f"       -> {resume_line[:90]}")

    print("\nWeakest matches:")
    for sim, job_line, resume_line in details[-3:]:
        print(f"  {sim:.2f} | {job_line[:90]}")
        print(f"       -> {resume_line[:90]}")