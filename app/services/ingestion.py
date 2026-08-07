import csv

from app.core.database import SessionLocal

from app.models.job import JobPosting
from app.models.skill import Skill
from app.models.job_skill import JobSkill


# Temporary skill dictionary
# This will eventually be replaced by
# the Atlas skill extraction engine.
KNOWN_SKILLS = [
    "Python",
    "SQL",
    "AWS",
    "Linux",
    "SIEM",
    "IAM",
    "Security",
    "APIs",
    "LLM",
    "AI",
    "Automation",
    "ETL",
]


def extract_skills(text: str):
    """
    Extract skills from job description text.

    Temporary version:
    Uses known skill matching.

    Future version:
    NLP/LLM-based extraction.
    """

    if not text:
        return []

    found = []

    text_lower = text.lower()

    for skill in KNOWN_SKILLS:

        if skill.lower() in text_lower:
            found.append(skill)

    return found


def get_or_create_skill(session, skill_name: str):
    """
    Retrieve an existing skill or create it.
    """

    skill = (
        session.query(Skill)
        .filter(
            Skill.name == skill_name
        )
        .first()
    )

    if skill:
        return skill

    skill = Skill(
        name=skill_name
    )

    session.add(skill)
    session.flush()

    return skill


def import_jobs(file_path: str):
    """
    Import job postings from a CSV file into Atlas.

    Creates:
    - JobPosting records
    - Skill records
    - JobSkill relationships
    """

    session = SessionLocal()

    try:

        with open(
            file_path,
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                job = JobPosting(
                    title=row["title"],
                    company=row["company"],
                    url=row.get("url"),
                    description=row.get("description"),
                    location=row.get("location"),
                    remote_status=row.get("remote_status"),
                )

                session.add(job)

                # Get database ID
                session.flush()

                skills = extract_skills(
                    row.get("description", "")
                )

                for skill_name in skills:

                    skill = get_or_create_skill(
                        session,
                        skill_name
                    )

                    job_skill = JobSkill(
                        job_id=job.id,
                        skill_id=skill.id,
                        confidence=1.0,
                    )

                    session.add(job_skill)

            session.commit()

    finally:
        session.close()