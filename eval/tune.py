import csv
import os
import sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "backend", "app"))

from skills import load_text
from keyword_match import keyword_match
from embedding_match import embedding_match

ROOT = os.path.join(HERE, "..")
THRESHOLDS = [0.30, 0.35, 0.40, 0.45]
KW_WEIGHTS = [0.0, 0.2, 0.4, 0.6, 0.8]


def load_pairs(label_file):
    """Score each pair once and keep the raw parts, so we can recombine them cheaply."""
    pairs = []
    with open(os.path.join(HERE, label_file), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            resume = load_text(os.path.join(ROOT, "data", "resumes", r["resume"] + ".txt"))
            job = load_text(os.path.join(ROOT, "data", "jobs", r["job"] + ".txt"))
            kw = keyword_match(resume, job)["score"]
            _, details = embedding_match(resume, job)
            pairs.append({
                "label": int(r["label"]),
                "kw": kw,
                "sims": [d[0] for d in details],
            })
    return pairs


def accuracy(pairs, threshold, w):
    for p in pairs:
        coverage = sum(1 for s in p["sims"] if s >= threshold) / len(p["sims"])
        p["score"] = w * p["kw"] + (1 - w) * coverage * 100
    good, total = 0.0, 0
    for a, b in combinations(pairs, 2):
        if a["label"] == b["label"]:
            continue
        hi, lo = (a, b) if a["label"] > b["label"] else (b, a)
        total += 1
        if hi["score"] > lo["score"]:
            good += 1
        elif hi["score"] == lo["score"]:
            good += 0.5
    return good / total if total else 0.0


easy = load_pairs("labels.csv")
hard = load_pairs("labels_paraphrased.csv")

results = []
for t in THRESHOLDS:
    for w in KW_WEIGHTS:
        a = accuracy(easy, t, w)
        b = accuracy(hard, t, w)
        results.append((min(a, b), t, w, a, b))
results.sort(reverse=True)

print("Sorted by the WORSE of the two accuracies (best all-round settings first)")
print("Current settings are threshold 0.35, keyword weight 0.4\n")
print(f"{'threshold':>9} {'kw weight':>9} {'original':>9} {'paraphrased':>12} {'worst':>6}")
for worst, t, w, a, b in results:
    mark = "  <- current" if (t == 0.35 and w == 0.4) else ""
    print(f"{t:>9.2f} {w:>9.1f} {a*100:>8.0f}% {b*100:>11.0f}% {worst*100:>5.0f}%{mark}")