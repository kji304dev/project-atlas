from app.intelligence.capability_assessment import assess_capabilities


kevin_skills = [
    "Python",
    "APIs",
    "Security",
    "Linux",
    "Automation",
    "SQL",
]


results = assess_capabilities(
    kevin_skills
)


print("=" * 70)
print("Kevin Capability Profile")
print("=" * 70)


for capability in results:

    print()
    print(
        capability["capability"]
    )

    print(
        f"Score: {capability['score']}%"
    )

    print(
        "Strengths:",
        ", ".join(capability["matched"])
    )

    print(
        "Gaps:",
        ", ".join(capability["missing"])
    )