import csv

JOBS = ["job1", "job2", "job3", "job4", "job5"]

# labels per resume, in the order of JOBS: 2 = strong, 1 = partial, 0 = weak
LABELS = {
    "aarav_data":       [1, 2, 0, 0, 0],
    "meera_fullstack":  [0, 0, 2, 0, 2],
    "rohan_frontend":   [0, 0, 1, 2, 1],
    "sneha_ml":         [1, 1, 0, 0, 0],
    "karthik_java":     [0, 0, 1, 0, 1],
    "divya_automation": [2, 0, 0, 0, 0],
    "arjun_cloud":      [1, 1, 1, 0, 1],
    "priya_marketing":  [0, 0, 0, 1, 0],
}

with open("eval/labels.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["resume", "job", "label"])
    for resume, row in LABELS.items():
        for job, label in zip(JOBS, row):
            writer.writerow([resume, job, label])

print("Wrote", len(LABELS) * len(JOBS), "labeled pairs to eval/labels.csv")