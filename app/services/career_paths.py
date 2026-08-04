from app.core.database import SessionLocal
from app.models.career_path import CareerPath


CAREERS = [
    {
        "name": "AI Solutions Engineer",
        "description": (
            "Build and implement AI-powered solutions "
            "for customers using APIs, automation, and LLMs."
        ),
        "timeline": 4,
        "salary": "$120k-$180k",
    },
    {
        "name": "Cloud Security Engineer",
        "description": (
            "Design and maintain secure cloud systems "
            "using AWS, IAM, SIEM, and automation."
        ),
        "timeline": 6,
        "salary": "$120k-$170k",
    },
    {
        "name": "Data Engineer",
        "description": (
            "Build data pipelines, ETL systems, "
            "and analytics infrastructure."
        ),
        "timeline": 6,
        "salary": "$110k-$170k",
    },
]


def seed_career_paths():

    session = SessionLocal()

    try:
        for career_data in CAREERS:

            existing = (
                session.query(CareerPath)
                .filter_by(
                    name=career_data["name"]
                )
                .first()
            )

            if existing:
                continue

            career = CareerPath(
                name=career_data["name"],
                description=career_data["description"],
                typical_timeline_months=career_data["timeline"],
                salary_range=career_data["salary"],
            )

            session.add(career)

        session.commit()

        print("Career paths loaded.")

    finally:
        session.close()