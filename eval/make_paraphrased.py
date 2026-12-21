import csv

RESUMES = {
    "aarav_data_p": """AARAV MEHTA
B.Tech Information Technology, 2026
EXPERIENCE
Business Analytics Intern | RetailWorks
Worked with two years of sales records in spreadsheets and database queries to spot trends in revenue and product returns.
Created interactive visual summaries that the sales team opened every Monday to track performance.
Explained what the numbers meant to managers and suggested changes to the discount policy.
PROJECTS
Customer Churn Study: examined telecom customer records, drew charts, and wrote up what we learned about why people leave.
""",
    "meera_fullstack_p": """MEERA IYER
B.Tech Computer Science, 2025
EXPERIENCE
Software Engineering Intern | Webcraft
Built interface pieces for an online booking website and server-side endpoints that the interface talks to.
Designed how user and order information is stored in a document database and wrote the lookups.
Fixed defects and gave feedback on teammates' code changes in a team of five.
PROJECTS
Expense Tracker: complete web app with sign-in, charts and a live hosted demo.
""",
    "sneha_ml_p": """SNEHA REDDY
B.Tech CSE, 2026
EXPERIENCE
Data Modelling Intern | DataNest
Trained and tuned predictive models that sort customer comments into categories, reaching 88 percent accuracy.
Prepared and cleaned datasets and kept a shared log of every experiment.
PROJECTS
Sentiment Study: adapted a pretrained language model to judge the tone of product reviews.
Leaf Disease Detector: built a convolutional neural network to spot plant diseases from photos.
""",
    "divya_automation_p": """DIVYA NAIR
B.Sc Computer Science, 2025
EXPERIENCE
Operations Intern | BrightPath Consulting
Observed how the team spent its days and spotted repetitive chores that a computer could handle instead.
Set up no-code connectors that moved form submissions into spreadsheets and sent follow-up emails on their own, saving about 6 hours a week.
Tried several chatbot assistants for drafting summaries and wrote a how-to guide so colleagues could use them.
Wrote clear step-by-step instructions for every setup and posted a progress update each week.
""",
}

JOBS = ["job1", "job2", "job3", "job4", "job5"]

# same labels as the original versions of these resumes
LABELS = {
    "aarav_data_p":       [1, 2, 0, 0, 0],
    "meera_fullstack_p":  [0, 0, 2, 0, 2],
    "sneha_ml_p":         [1, 1, 0, 0, 0],
    "divya_automation_p": [2, 0, 0, 0, 0],
}

for name, text in RESUMES.items():
    with open(f"data/resumes/{name}.txt", "w", encoding="utf-8") as f:
        f.write(text.strip() + "\n")

with open("eval/labels_paraphrased.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["resume", "job", "label"])
    for resume, row in LABELS.items():
        for job, label in zip(JOBS, row):
            writer.writerow([resume, job, label])

print("Created", len(RESUMES), "paraphrased resumes and", len(LABELS) * len(JOBS), "labeled pairs")