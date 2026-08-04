from sqlalchemy import func

from app.core.database import SessionLocal
from app.models.skill import Skill
from app.models.job_skill import JobSkill
from app.models.job import JobPosting


def analyze_skill_demand():

    session = SessionLocal()

    try:
        total_jobs = session.query(JobPosting).count()

        results = (
            session.query(
                Skill.name,
                func.count(JobSkill.job_id).label("job_count")
            )
            .join(
                JobSkill,
                Skill.id == JobSkill.skill_id
            )
            .group_by(
                Skill.name
            )
            .order_by(
                func.count(JobSkill.job_id).desc()
            )
            .all()
        )

        print("\nSkill Demand Analysis")
        print("=" * 40)

        for skill, count in results:

            percentage = (
                count / total_jobs * 100
                if total_jobs
                else 0
            )

            print(
                f"{skill:<20} "
                f"{count} jobs "
                f"({percentage:.1f}%)"
            )

    finally:
        session.close()