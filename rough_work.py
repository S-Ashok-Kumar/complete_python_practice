from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

path = "/mnt/data/Software_Engineer_Learning_Roadmap.docx"

doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.7)
sec.bottom_margin = Inches(0.7)
sec.left_margin = Inches(0.8)
sec.right_margin = Inches(0.8)

styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(10.5)
styles["Title"].font.name = "Aptos Display"
styles["Title"].font.size = Pt(24)
styles["Heading 1"].font.name = "Aptos Display"
styles["Heading 1"].font.size = Pt(16)
styles["Heading 2"].font.name = "Aptos"
styles["Heading 2"].font.size = Pt(12)

title = doc.add_paragraph(style="Title")
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title.add_run("Software Engineer Learning Roadmap")

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Goal: Learn to design, build, test, deploy, and maintain complete software independently.")
r.bold = True

doc.add_heading("1. Core Learning Path", level=1)

sections = [
    ("1. Python Programming", [
        "Master Python fundamentals: data types, conditions, loops, functions, collections, exceptions, files, modules, and packages.",
        "Go deeper into OOP, decorators, generators, context managers, type hints, logging, debugging, and asynchronous programming.",
        "Focus on writing clean, reusable, maintainable code—not only syntax."
    ]),
    ("2. Problem Solving & Data Structures", [
        "Practice strings, arrays/lists, dictionaries/hash maps, stacks, queues, linked lists, trees, graphs, recursion, searching, and sorting.",
        "Learn time and space complexity.",
        "Build the habit: understand the problem → break it down → design logic → code → test → improve."
    ]),
    ("3. SQL & Database Design", [
        "Learn SQL thoroughly: joins, subqueries, CTEs, constraints, indexes, transactions, views, normalization, and query optimization.",
        "Learn how to design tables, relationships, primary keys, and foreign keys for real applications.",
        "Use MySQL or PostgreSQL for projects."
    ]),
    ("4. Web & HTTP Fundamentals", [
        "Understand client-server architecture, HTTP/HTTPS, requests, responses, methods, status codes, headers, cookies, sessions, DNS, IP addresses, ports, and basic TCP/IP.",
        "Understand what happens from entering a website address until the page appears."
    ]),
    ("5. Python Backend Development", [
        "Learn FastAPI or Django.",
        "Build REST APIs and understand routing, JSON, validation, business logic, authentication, authorization, error handling, and database integration.",
        "Create CRUD applications: Create, Read, Update, Delete."
    ]),
    ("6. Frontend Development", [
        "Learn HTML, CSS, and JavaScript fundamentals.",
        "Then learn React to build interactive user interfaces.",
        "Learn how the frontend communicates with backend APIs."
    ]),
    ("7. Git & GitHub", [
        "Use Git throughout every project.",
        "Learn repositories, commits, branches, merging, pull requests, merge conflicts, rebase, tags, reset/revert, and .gitignore."
    ]),
    ("8. Software Testing", [
        "Learn unit, integration, API, and end-to-end testing.",
        "Use pytest for Python applications.",
        "Treat testing as part of development rather than a separate activity."
    ]),
    ("9. Linux", [
        "Learn the terminal, filesystem, permissions, processes, environment variables, SSH, logs, package management, and basic networking commands."
    ]),
    ("10. Docker", [
        "Learn containers, images, Dockerfiles, volumes, networks, and Docker Compose.",
        "Use Docker to package applications so they run consistently across environments."
    ]),
    ("11. CI/CD", [
        "Understand the pipeline: build → test → package → deploy.",
        "Practice with Jenkins or GitHub Actions on your own projects."
    ]),
    ("12. Cloud & Deployment", [
        "Learn the basics of compute, storage, databases, networking, DNS, secrets, monitoring, and load balancing.",
        "Deploy your own application so it is accessible on the internet."
    ]),
    ("13. System Design", [
        "Study after gaining practical development experience.",
        "Learn monoliths, microservices, caching, queues, load balancers, database scaling, API gateways, distributed systems, and fault tolerance."
    ]),
]

for heading, bullets in sections:
    doc.add_heading(heading, level=2)
    for b in bullets:
        doc.add_paragraph(b, style="List Bullet")

doc.add_heading("2. Recommended Learning Order", level=1)
order = [
    "Python", "Problem Solving & DSA", "SQL & Database Design",
    "Web / HTTP Fundamentals", "FastAPI or Django", "REST APIs",
    "HTML / CSS / JavaScript", "React", "Git & GitHub",
    "Testing", "Linux", "Docker", "CI/CD", "Cloud", "System Design"
]
p = doc.add_paragraph()
p.add_run(" → ".join(order)).bold = True

doc.add_paragraph(
    "Do not wait to completely finish one subject before touching the next. "
    "Learn the fundamentals, apply them in a project, and deepen your knowledge as the project grows."
)

doc.add_heading("3. Main Project-Based Learning Strategy", level=1)
doc.add_paragraph(
    "Build one application and continuously improve it. A Car Management System is a good starting project because it can grow from a simple Python program into a complete web application."
)

project_steps = [
    ("Version 1 — Python", "Build a command-line application to add, view, search, update, and delete cars."),
    ("Version 2 — Database", "Store car information in MySQL/PostgreSQL instead of temporary Python data structures."),
    ("Version 3 — Backend API", "Build REST APIs using FastAPI or Django and connect them to the database."),
    ("Version 4 — Frontend", "Build a web interface using HTML/CSS/JavaScript and later React."),
    ("Version 5 — Real Features", "Add registration, login, authentication, authorization, search, pagination, validation, logging, and testing."),
    ("Version 6 — Docker", "Containerize the application."),
    ("Version 7 — CI/CD", "Automatically build and test the application and prepare deployments."),
    ("Version 8 — Cloud", "Deploy the complete application online.")
]
for name, desc in project_steps:
    p = doc.add_paragraph(style="List Number")
    r = p.add_run(name + ": ")
    r.bold = True
    p.add_run(desc)

doc.add_heading("4. What to Focus on Daily", level=1)
daily = [
    "Learn one software concept.",
    "Write code yourself instead of only watching tutorials.",
    "Solve at least one programming/problem-solving exercise.",
    "Work on your main project.",
    "Use Git to save meaningful changes.",
    "Read documentation when you encounter something unfamiliar.",
    "Debug your own errors and understand why they happened."
]
for x in daily:
    doc.add_paragraph(x, style="List Bullet")

doc.add_heading("5. Target Skill", level=1)
p = doc.add_paragraph()
p.add_run("The final goal is not to memorize technologies. ").bold = True
p.add_run(
    "You should be able to take an idea, break it into components, design the database and backend, "
    "build the frontend, test the system, manage the code with Git, package it with Docker, "
    "deploy it, and maintain it."
)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Idea → Design → Code → Database → API → Frontend → Test → Deploy → Maintain")
r.bold = True
r.font.size = Pt(12)

doc.save(path)
print(path)
