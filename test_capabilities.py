from app.core.database import SessionLocal
from app.models.capability import Capability


session = SessionLocal()

capabilities = session.query(Capability).all()

print("=" * 70)
print("Atlas Capability Intelligence")
print("=" * 70)

for capability in capabilities:
    print()
    print(capability.name)
    print("-" * len(capability.name))
    print(capability.description)

session.close()