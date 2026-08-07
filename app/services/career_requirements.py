from app.core.database import SessionLocal
from app.models.career_path import CareerPath
from app.models.skill import Skill
from app.models.career_skill import CareerSkill


CAREER_REQUIREMENTS = {
    "AI Solutions Engineer": [
        "Python",
        "APIs",
        "LLM",
        "AI",
        "Automation",
    ],
    "Cloud Security Engineer": [
        "AWS",
        "IAM",
        "Security",
        "Linux",
        "SIEM",
    ],
    "Data Engineer": [
        "Python",
        "SQL",
        "ETL",
        "APIs",
    ],
}


def load_career_requirements():
    session = SessionLocal()

    try:
        for career_name, skill_names in CAREER_REQUIREMENTS.items():

            career = (
                session.query(CareerPath)
                .filter_by(name=career_name)
                .first()
            )

            if career is None:
                continue

            for skill_name in skill_names:

                skill = (
                    session.query(Skill)
                    .filter_by(name=skill_name)
                    .first()
                )

                if skill is None:
                    print(f"Skill not found: {skill_name}")
                    continue

                existing = (
                    session.query(CareerSkill)
                    .filter_by(
                        career_id=career.id,
                        skill_id=skill.id,
                    )
                    .first()
                )

                if existing is not None:
                    continue

                session.add(
                    CareerSkill(
                        career_id=career.id,
                        skill_id=skill.id,
                    )
                )

        session.commit()
        print("Career requirements loaded.")

    finally:
        session.close()
