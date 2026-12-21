import csv
import os
import sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "backend", "app"))

from skills import load_text
from keyword_match import keyword_match
from embedding_match import embedding_match
from matcher import EVIDENCE_THRESHOLD, KEYWORD_WEIGHT, EMBEDDING_WEIGHT

ROOT = os.path.join(HERE, "..")
METHODS = ["keyword", "embedding", "combined"]
LABEL_FILE = sys.argv[1] if len(sys.argv) > 1 else "labels.csv"


def score_pair(resume_text, job_text):
    kw = keyword_match(resume_text, job_text)["score"]
    avg_sim, details = embedding_match(resume_text, job_text)
    coverage = sum(1 for d in details if d[0] >= EVIDENCE_THRESHOLD) / len(details)
    combined = KEYWORD_WEIGHT * kw + EMBEDDING_WEIGHT * coverage * 100
    return {"keyword": kw, "embedding": avg_sim * 100, "combined": combined}


def ranking_accuracy(rows, method):
    """Among pairs with different labels, how often does the higher label score higher?"""
    good, total = 0.0, 0
    for a, b in combinations(rows, 2):
        if a["label"] == b["label"]:
            continue
        hi, lo = (a, b) if a["label"] > b["label"] else (b, a)
        total += 1
        if hi[method] > lo[method]:
            good += 1
        elif hi[method] == lo[method]:
            good += 0.5
    return good / total if total else 0.0


rows = []
with open(os.path.join(HERE, LABEL_FILE), encoding="utf-8") as f:
    for r in csv.DictReader(f):
        resume = load_text(os.path.join(ROOT, "data", "resumes", r["resume"] + ".txt"))
        job = load_text(os.path.join(ROOT, "data", "jobs", r["job"] + ".txt"))
        scores = score_pair(resume, job)
        rows.append({"resume": r["resume"], "job": r["job"], "label": int(r["label"]), **scores})

print(f"Label file: {LABEL_FILE}")
print(f"Scored {len(rows)} pairs\n")

print("Average score by true label (a good method rises from 0 to 2):")
print(f"{'method':<11}{'weak (0)':>10}{'partial (1)':>13}{'strong (2)':>12}")
for m in METHODS:
    avgs = []
    for lab in (0, 1, 2):
        vals = [r[m] for r in rows if r["label"] == lab]
        avgs.append(sum(vals) / len(vals) if vals else 0)
    print(f"{m:<11}{avgs[0]:>10.1f}{avgs[1]:>13.1f}{avgs[2]:>12.1f}")

print("\nRanking accuracy (50% = coin flip, 100% = perfect):")
for m in METHODS:
    print(f"  {m:<10} {ranking_accuracy(rows, m) * 100:.0f}%")

print("\nStrong-fit pairs (label 2), combined score:")
for r in sorted((r for r in rows if r["label"] == 2), key=lambda r: r["combined"]):
    print(f"  {r['combined']:5.1f}  {r['resume']} -> {r['job']}")

print("\nHighest-scoring weak pairs (label 0), combined score:")
for r in sorted((r for r in rows if r["label"] == 0), key=lambda r: -r["combined"])[:5]:
    print(f"  {r['combined']:5.1f}  {r['resume']} -> {r['job']}")

out_name = "results_" + os.path.splitext(LABEL_FILE)[0] + ".csv"
with open(os.path.join(HERE, out_name), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
print("\nSaved eval/" + out_name)