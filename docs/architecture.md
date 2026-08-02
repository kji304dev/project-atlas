# Project Atlas Architecture Document v1.0

## 1. Project Vision

Atlas is a labor-market intelligence engine that collects, analyzes, and transforms job-market data into actionable career insights.

Atlas answers questions such as:

- Which technical roles are growing?
- Which skills appear most frequently?
- Which technologies are employers requesting?
- Which career paths have the strongest fit?
- What skill gaps prevent a candidate from transitioning?
- Which certifications or projects provide the highest ROI?

---

# 2. Core Philosophy

Atlas follows this pipeline:

Collect → Normalize → Analyze → Recommend

More specifically:

Raw Job Data
    |
    v
Structured Job Records
    |
    v
Skill Extraction
    |
    v
Market Analysis
    |
    v
Career Intelligence

---

# 3. High-Level Architecture

Job Sources
    |
    v
Data Ingestion
    |
    v
Database
    |
    v
AI Extraction
    |
    v
Analytics Engine
    |
    v
Dashboard Insights

---

# 4. Application Structure

project-atlas/

app/

- core/
  - config.py
  - database.py

- models/
  - job.py
  - company.py
  - skill.py

- services/
  - ingestion.py
  - extraction.py
  - analytics.py

- utils/
  - helpers.py

data/

- raw/
- processed/

tests/

main.py

requirements.txt

README.md

---

# 5. Database Design

## Jobs

Stores job posting information.

Fields:

- id
- title
- company_id
- url
- description
- location
- remote_status
- salary_min
- salary_max
- posted_date
- created_at


## Companies

Stores employer information.

Fields:

- id
- name
- industry
- size
- website


## Skills

Stores extracted technical skills.

Examples:

- Python
- AWS
- Terraform
- SQL
- OpenAI API
- Docker
- Kubernetes


## Job Skills

Connects jobs with required skills.

Fields:

- job_id
- skill_id
- confidence_score

---

# 6. Services

## Ingestion Service

Purpose:

Collect job data from sources.

Sources may include:

- APIs
- Career pages
- Job boards
- CSV imports


## Extraction Service

Purpose:

Use AI to analyze job descriptions.

Extract:

- Skills
- Experience requirements
- Technologies
- Certifications


## Analytics Service

Purpose:

Generate labor-market insights.

Examples:

- Most requested skills
- Fastest-growing roles
- Career transition difficulty

---

# 7. MVP Roadmap

## Version 0.1

- Python application
- Database
- Import job records
- Store jobs
- Display summaries


## Version 0.2

- AI extraction
- Skill detection
- Experience extraction


## Version 0.3

- Dashboard automation
- Career scoring


## Version 1.0

- Web application
- User profiles
- Multiple career paths
