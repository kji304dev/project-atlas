from app.core.database import SessionLocal

from app.models.capability import Capability
from app.models.capability_skill import CapabilitySkill
from app.models.skill import Skill


CAPABILITY_DEFINITIONS = {

    "Technical Problem Solving": {
        "description": (
            "Ability to diagnose, troubleshoot, "
            "and resolve complex technical problems."
        ),
        "skills": [
            "Python",
            "APIs",
            "Security",
            "Linux",
        ],
    },

    "Automation Engineering": {
        "description": (
            "Ability to automate workflows and "
            "improve operational efficiency."
        ),
        "skills": [
            "Python",
            "Automation",
            "APIs",
        ],
    },

    "AI Application Development": {
        "description": (
            "Ability to build applications using "
            "AI and language models."
        ),
        "skills": [
            "Python",
            "LLM",
            "AI",
            "APIs",
        ],
    },

    "Data Engineering": {
        "description": (
            "Ability to build systems for "
            "processing and analyzing data."
        ),
        "skills": [
            "Python",
            "SQL",
            "ETL",
        ],
    },
}


def build_capabilities():

    session = SessionLocal()

    try:

        for name, definition in CAPABILITY_DEFINITIONS.items():

            capability = (
                session.query(Capability)
                .filter_by(name=name)
                .first()
            )

            if not capability:

                capability = Capability(
                    name=name,
                    description=definition["description"],
                )

                session.add(capability)
                session.commit()


            for skill_name in definition["skills"]:

                skill = (
                    session.query(Skill)
                    .filter_by(name=skill_name)
                    .first()
                )

                if not skill:
                    continue


                existing = (
                    session.query(CapabilitySkill)
                    .filter_by(
                        capability_id=capability.id,
                        skill_id=skill.id,
                    )
                    .first()
                )


                if not existing:

                    relationship = CapabilitySkill(
                        capability_id=capability.id,
                        skill_id=skill.id,
                        importance=1.0,
                    )

                    session.add(relationship)


            session.commit()

            print(
                f"Capability mapped: {name}"
            )

    finally:
        session.close()