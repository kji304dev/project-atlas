from app.core.database import SessionLocal
from app.models.job import JobPosting
from app.models.skill import Skill
from app.models.job_skill import JobSkill


# Canonical Atlas skill catalog.
#
# These skills exist independently of the current job dataset.
# Job postings provide evidence of market demand for these skills,
# but they do not determine whether a skill exists in Atlas.
SKILL_LIBRARY = [
    "Python",
    "SQL",
    "AWS",
    "Azure",
    "GCP",
    "Terraform",
    "Docker",
    "Kubernetes",
    "Linux",
    "SIEM",
    "IAM",
    "JavaScript",
    "APIs",
    "LLM",
    "AI",
    "Automation",
    "ETL",
    "Data Engineering",
    "Security",
]


def seed_skill_library(session):
    """
    Ensure every skill in the canonical Atlas skill catalog
    exists in the database.
    """

    for skill_name in SKILL_LIBRARY:

        existing = (
            session.query(Skill)
            .filter_by(name=skill_name)
            .first()
        )

        if existing:
            continue

        session.add(
            Skill(
                name=skill_name
            )
        )

    session.commit()


def extract_skills(text):
    """
    Identify known skills from text.
    """

    found = []

    if not text:
        return found

    text_lower = text.lower()

    for skill in SKILL_LIBRARY:

        if skill.lower() in text_lower:
            found.append(skill)

    return found


def process_jobs():
    """
    Seed the canonical skill library, then extract skills from
    all job descriptions and create job-skill relationships.

    Running this function repeatedly is safe.
    """

    session = SessionLocal()

    try:

        # Ensure the complete canonical skill catalog exists.
        seed_skill_library(session)

        # Extract skills from all job postings.
        jobs = (
            session.query(JobPosting)
            .all()
        )

        for job in jobs:

            skills = extract_skills(
                job.description or ""
            )

            for skill_name in skills:

                skill = (
                    session.query(Skill)
                    .filter_by(name=skill_name)
                    .first()
                )

                if not skill:
                    continue

                # Prevent duplicate job-skill relationships.
                existing_link = (
                    session.query(JobSkill)
                    .filter_by(
                        job_id=job.id,
                        skill_id=skill.id
                    )
                    .first()
                )

                if existing_link:
                    continue

                job_skill = JobSkill(
                    job_id=job.id,
                    skill_id=skill.id
                )

                session.add(job_skill)

        session.commit()

        print("Skill extraction complete.")

    finally:

        session.close()