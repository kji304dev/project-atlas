from app.core.database import SessionLocal
from app.models.job import JobPosting
from app.models.skill import Skill
from app.models.job_skill import JobSkill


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


def extract_skills(text):
    """
    Identify known skills from text.
    """

    found = []

    if not text:
        return found

    text = text.lower()

    for skill in SKILL_LIBRARY:

        if skill.lower() in text:
            found.append(skill)

    return found


def process_jobs():
    """
    Extract skills from all job descriptions
    and create job-skill relationships.
    """

    session = SessionLocal()

    try:

        jobs = session.query(JobPosting).all()

        for job in jobs:

            skills = extract_skills(
                job.description or ""
            )

            for skill_name in skills:

                # Find or create skill
                skill = (
                    session.query(Skill)
                    .filter_by(name=skill_name)
                    .first()
                )

                if not skill:

                    skill = Skill(
                        name=skill_name
                    )

                    session.add(skill)
                    session.commit()


                # Prevent duplicate job-skill links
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