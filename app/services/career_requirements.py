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

        for career_name, skills in CAREER_REQUIREMENTS.items():

            career = (
                session.query(CareerPath)
                .filter_by(name=career_name)
                .first()
            )

            if not career:
                continue


            for skill_name in skills:

                skill = (
                    session.query(Skill)
                    .filter_by(name=skill_name)
                    .first()
                )

                if not skill:
                    continue


                exists = (
                    session.query(CareerSkill)
                    .filter_by(
                        career_id=career.id,
                        skill_id=skill.id
                    )
                    .first()
                )

                if exists:
                    continue


                link = CareerSkill(
                    career_id=career.id,
                    skill_id=skill.id
                )

                session.add(link)


        session.commit()

        print("Career requirements loaded.")


    finally:
        session.close()