from app.core.database import SessionLocal

from app.models.capability import Capability
from app.models.capability_skill import CapabilitySkill
from app.models.skill import Skill


def assess_capabilities(user_skills):

    session = SessionLocal()

    results = []

    try:

        user_skill_set = {
            skill.lower()
            for skill in user_skills
        }


        capabilities = (
            session.query(Capability)
            .all()
        )


        for capability in capabilities:

            mappings = (
                session.query(Skill)
                .join(
                    CapabilitySkill,
                    Skill.id == CapabilitySkill.skill_id
                )
                .filter(
                    CapabilitySkill.capability_id == capability.id
                )
                .all()
            )


            matched = []
            missing = []


            for skill in mappings:

                if skill.name.lower() in user_skill_set:
                    matched.append(skill.name)

                else:
                    missing.append(skill.name)


            score = 0

            if mappings:
                score = (
                    len(matched)
                    /
                    len(mappings)
                ) * 100


            results.append(
                {
                    "capability": capability.name,
                    "score": round(score, 1),
                    "matched": matched,
                    "missing": missing,
                }
            )


        return sorted(
            results,
            key=lambda x: x["score"],
            reverse=True,
        )


    finally:
        session.close()