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

# Atlas Skill Intelligence Graph

## Purpose

The Atlas Skill Intelligence Graph is the core intelligence layer of the platform.

Rather than treating skills as isolated keywords, Atlas models the relationships between skills, careers, job requirements, and learning paths.

The goal is to understand:

- Which combinations of skills create career opportunities
- Which skills are foundational prerequisites
- Which skills provide the highest career transition value
- Which missing skills represent the biggest opportunity for a user

Atlas is not designed to answer:

> "What skills are popular?"

Atlas is designed to answer:

> "Given a person's current capabilities and their target outcome, which skill combinations create the highest probability of success?"

---

# Skill Intelligence Model

Atlas represents career intelligence as a connected graph:
                Job Market Data
                       |
                       |
                Job Postings
                       |
                       |
                Required Skills
                       |
                       |
             Skill Intelligence Graph
                       |
      ------------------------------------
      |                                  |
      |                                  |


The Skill Intelligence Graph becomes the central intelligence layer connecting all Atlas features.

---

# Skill Relationships

Skills are not independent.

A single skill rarely creates career readiness. Employers typically look for combinations of technical abilities, domain knowledge, and supporting capabilities.

Example:
Data Engineer Career Cluster

Python
|
+---- SQL
|
+---- ETL
|
+---- Airflow
|
+---- Cloud Data Platforms


Atlas should identify:

- Skills commonly appearing together
- The strength of those relationships
- Which skills are prerequisites
- Which skills unlock additional opportunities

---

# Skill Relationship Types

## Co-occurrence

Measures how often skills appear together in job postings.

Example:
Python + SQL

Appears together:
78% of Data Engineer postings


---

## Dependency

Represents learning progression.

Example:
Python
↓
Data Processing
↓
ETL
↓
Data Pipelines


A user should not be recommended advanced skills before foundational skills.

---

## Career Association

Connects skill combinations to career outcomes.

Example:
Python
SQL
ETL
AWS

Strong association:
Data Engineer


---

## Skill Value

Not all skills provide equal career impact.

Atlas should consider:

- Market demand
- Salary impact
- Growth rate
- Number of available roles
- User's existing skills
- Time required to learn

The objective is not maximum skills.

The objective is maximum career leverage.

---

# Career Transition Intelligence

Atlas should evaluate transitions based on:
Current Capability Stack * Missing High-Value Skills * Labor Market Demand * Learning Effort = Career Transition Probability


Example:

A Technical Support Engineer transitioning to Data Engineering may already possess:

Existing:

✓ Troubleshooting
✓ APIs
✓ Python
✓ SQL
✓ Systems thinking
✓ Technical communication


Missing:
ETL
Cloud Data Services
Data Pipeline Architecture


Atlas should recognize this as a partial transition rather than treating the user as starting from zero.

---

# Product Differentiation

Many career platforms perform:
Resume → Keywords → Job Matches


Atlas focuses on:
Person
↓
Current Capability Graph
↓
Market Intelligence Graph
↓
Optimal Transition Path


The value comes from understanding relationships between skills, not simply identifying individual keywords.

---

# Future Development

The Skill Intelligence Graph will support:

- Personalized career recommendations
- Skill gap analysis
- Learning roadmaps
- Career transition forecasting
- Salary optimization
- Emerging skill detection
- Market trend analysis
