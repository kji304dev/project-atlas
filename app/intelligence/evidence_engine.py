from app.core.database import SessionLocal

from app.models.user_evidence import UserEvidence


EVIDENCE = [

    {
        "type": "work_experience",
        "title": "Technical Support Engineer - MetaMask",
        "description": (
            "Supported users and developers "
            "troubleshooting blockchain applications, "
            "APIs, security issues, and integrations."
        ),
    },

    {
        "type": "project",
        "title": "ADI Data Infrastructure",
        "description": (
            "Built a Python multi-agent system "
            "for ingesting, cleaning, and grading "
            "operational data."
        ),
    },

    {
        "type": "project",
        "title": "iBuddy Automation Tool",
        "description": (
            "Created Python automation tooling "
            "to analyze support conversations."
        ),
    },

]


def build_evidence():

    session = SessionLocal()

    try:

        for item in EVIDENCE:

            existing = (
                session.query(UserEvidence)
                .filter_by(
                    title=item["title"]
                )
                .first()
            )

            if existing:
                continue


            evidence = UserEvidence(
                evidence_type=item["type"],
                title=item["title"],
                description=item["description"],
            )

            session.add(evidence)

            print(
                f"Evidence created: {item['title']}"
            )


        session.commit()


    finally:
        session.close()