from app.core.database import SessionLocal

from app.models.user_evidence import UserEvidence
from app.models.evidence_skill import EvidenceSkill
from app.models.skill import Skill


session = SessionLocal()

evidence_items = session.query(UserEvidence).all()

print("=" * 70)
print("Atlas Evidence Intelligence")
print("=" * 70)

for evidence in evidence_items:

    print()
    print(evidence.title)
    print("-" * len(evidence.title))
    print(evidence.description)

    mappings = (
        session.query(Skill, EvidenceSkill)
        .join(
            EvidenceSkill,
            Skill.id == EvidenceSkill.skill_id
        )
        .filter(
            EvidenceSkill.evidence_id == evidence.id
        )
        .all()
    )

    print()
    print("Demonstrated Skills:")

    for skill, relationship in mappings:
        print(
            f"  - {skill.name} "
            f"(confidence: "
            f"{relationship.confidence:.1f})"
        )

session.close()