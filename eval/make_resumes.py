import os

RESUMES = {
    "aarav_data": """AARAV MEHTA
B.Tech Information Technology, 2026 | CGPA 8.1
SKILLS
Python, SQL, Pandas, NumPy, Excel, Power BI, Tableau, Statistics
EXPERIENCE
Data Analyst Intern | RetailWorks
Cleaned and analysed 2 years of sales data using Pandas and SQL.
Built weekly Power BI dashboards that tracked revenue and returns for the sales team.
Presented insights to managers and recommended changes to the discount strategy.
PROJECTS
Customer Churn Analysis: explored telecom data, built charts in Tableau, and summarised findings in a report.
""",
    "meera_fullstack": """MEERA IYER
B.Tech Computer Science, 2025 | CGPA 7.9
SKILLS
JavaScript, React, Node.js, Express, MongoDB, REST APIs, Git, GitHub, HTML, CSS
EXPERIENCE
Full Stack Developer Intern | Webcraft
Built React components and Node.js REST APIs for an online booking platform.
Designed MongoDB schemas and wrote queries for user and order data.
Fixed bugs and reviewed pull requests with a team of five developers.
PROJECTS
Expense Tracker: MERN stack app with login, charts and a deployed live demo.
""",
    "rohan_frontend": """ROHAN VERMA
Diploma in Computer Engineering, 2025
SKILLS
HTML, CSS, JavaScript, basic React, Figma, responsive design, Git
PROJECTS
Built a responsive portfolio website with HTML, CSS and JavaScript.
Recreated a restaurant landing page from a Figma design, mobile friendly.
Made a to-do list app in JavaScript that saves tasks in the browser.
ACTIVITIES
Volunteered as the designer for the college fest website.
""",
    "sneha_ml": """SNEHA REDDY
B.Tech CSE (AI and ML), 2026 | CGPA 8.4
SKILLS
Python, scikit-learn, TensorFlow, PyTorch, Pandas, NumPy, NLP, machine learning, deep learning
EXPERIENCE
Machine Learning Intern | DataNest
Trained and tuned classification models on customer text data, reaching 88 percent accuracy.
Cleaned and prepared datasets and tracked experiments in a shared notebook.
PROJECTS
Sentiment Analysis: fine-tuned a transformer model on product reviews.
Image Classifier: built a CNN in TensorFlow to detect plant diseases.
""",
    "karthik_java": """KARTHIK RAO
B.Tech Computer Science, 2025 | CGPA 7.4
SKILLS
Java, Spring Boot, MySQL, OOP, data structures, algorithms, Git, Maven
EXPERIENCE
Java Developer Intern | CodeBridge
Developed Spring Boot services and MySQL queries for an inventory system.
Applied object-oriented design and wrote unit tests for core modules.
PROJECTS
Library Management System: Java application with MySQL and a simple desktop interface.
Solved 300+ data structure and algorithm problems on coding platforms.
""",
    "divya_automation": """DIVYA NAIR
B.Sc Computer Science, 2025
SKILLS
Python scripting, process automation, Zapier, Google Sheets, ChatGPT and other AI tools, documentation
EXPERIENCE
Operations Intern | BrightPath Consulting
Studied daily team processes and found repetitive tasks that could be automated.
Built Zapier workflows that moved form data into spreadsheets and sent follow-up emails, saving about 6 hours a week.
Tested several AI tools for drafting reports and wrote a guide so colleagues could use them.
Wrote clear step-by-step documentation for each workflow and shared progress updates every week.
""",
    "arjun_cloud": """ARJUN SINGH
B.Tech Computer Science, 2025 | CGPA 7.6
SKILLS
Python, AWS, Docker, Linux, PostgreSQL, Git, GitHub, CI/CD, REST APIs
EXPERIENCE
Backend and Cloud Intern | CloudLeaf
Deployed Python services on AWS using Docker containers.
Managed PostgreSQL databases and wrote shell scripts on Linux servers.
Set up automated build pipelines with GitHub Actions.
PROJECTS
URL Shortener: Python API with PostgreSQL, containerised and hosted on AWS.
""",
    "priya_marketing": """PRIYA KAPOOR
BBA Marketing, 2025
SKILLS
Social media, content writing, Canva, SEO basics, communication, event planning
EXPERIENCE
Marketing Intern | GlowUp Studio
Wrote weekly Instagram and blog content that grew followers by 30 percent.
Designed posters and reels in Canva and planned two promotional events.
Reported campaign results to the manager each month.
ACTIVITIES
Led the publicity team of the college cultural committee.
""",
}

os.makedirs("data/resumes", exist_ok=True)
for name, text in RESUMES.items():
    with open(f"data/resumes/{name}.txt", "w", encoding="utf-8") as f:
        f.write(text.strip() + "\n")

print("Created", len(RESUMES), "synthetic resumes in data/resumes/")