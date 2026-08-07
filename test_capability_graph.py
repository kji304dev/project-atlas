from app.core.database import SessionLocal

from app.models.capability import Capability
from app.models.capability_skill import CapabilitySkill
from app.models.skill import Skill


session = SessionLocal()


capabilities = session.query(Capability).all()


print("=" * 70)
print("Atlas Capability Graph")
print("=" * 70)


for capability in capabilities:

    print()
    print(capability.name)
    print("-" * len(capability.name))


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


    for skill in mappings:
        print(f"  - {skill.name}")


session.close()