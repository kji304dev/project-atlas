from app.core.database import SessionLocal
from app.models.user_profile import UserProfile


def create_profile():

    session = SessionLocal()

    try:
        existing_profile = (
            session.query(UserProfile)
            .filter_by(name="Kevin")
            .first()
        )

        if existing_profile:
            print("Kevin profile already exists.")
            return

        profile = UserProfile(
            name="Kevin",
            current_role="Technical Operations Engineer",
            years_experience=5,
            education="Bachelor of Science in Computer Science",
            skills=(
                "Python, SQL, APIs, AI Tools, "
                "Technical Support, Security, "
                "Customer Operations, Blockchain"
            ),
            target_roles=(
                "AI Solutions Engineer, "
                "Cloud Security Engineer, "
                "Data Engineer"
            ),
            salary_target=150000,
            timeline_months=6,
            remote_required=True,
        )

        session.add(profile)
        session.commit()

        print("Kevin profile created.")

    finally:
        session.close()