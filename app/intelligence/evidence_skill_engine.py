from app.core.database import SessionLocal

from app.models.user_evidence import UserEvidence
from app.models.evidence_skill import EvidenceSkill
from app.models.skill import Skill


EVIDENCE_SKILLS = {
    "Technical Support Engineer - MetaMask": {
        "Python": 0.9,
        "APIs": 1.0,
        "Security": 0.9,
        "Linux": 0.7,
    },

    "ADI Data Infrastructure": {
        "Python": 1.0,
        "ETL": 1.0,
        "Automation": 0.9,
        "AI": 0.8,
    },

    "iBuddy Automation Tool": {
        "Python": 1.0,
        "Automation": 1.0,
        "APIs": 0.8,
    },
}


def build_evidence_skill_relationships():

    session = SessionLocal()

    try:

        for evidence_title, skills in EVIDENCE_SKILLS.items():

            evidence = (
                session.query(UserEvidence)
                .filter_by(title=evidence_title)
                .first()
            )

            if not evidence:
                print(
                    f"Evidence not found: {evidence_title}"
                )
                continue

            for skill_name, confidence in skills.items():

                skill = (
                    session.query(Skill)
                    .filter_by(name=skill_name)
                    .first()
                )

                if not skill:
                    print(
                        f"Skill not found: {skill_name}"
                    )
                    continue

                existing = (
                    session.query(EvidenceSkill)
                    .filter_by(
                        evidence_id=evidence.id,
                        skill_id=skill.id,
                    )
                    .first()
                )

                if existing:
                    existing.confidence = confidence
                    continue

                relationship = EvidenceSkill(
                    evidence_id=evidence.id,
                    skill_id=skill.id,
                    confidence=confidence,
                )

                session.add(relationship)

                print(
                    f"Evidence mapped: "
                    f"{evidence_title} -> "
                    f"{skill_name}"
                )

        session.commit()

    finally:
        session.close()