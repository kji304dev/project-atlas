from app.core.database import SessionLocal
from app.models.user_profile import UserProfile


def create_profile():

    session = SessionLocal()

    try:
        profile = (
            session.query(UserProfile)
            .filter_by(name="Kevin")
            .first()
        )

        if profile:
            print("Kevin profile exists. Updating...")

            profile.current_role = (
                "Technical Operations Engineer"
            )

            profile.years_experience = 5

            profile.education = (
                "Bachelor of Science in Computer Science"
            )

            profile.skills = (
                "Python, SQL, APIs, AI Tools, "
                "Technical Support, Security, "
                "Customer Operations, Blockchain"
            )

            profile.target_roles = (
                "AI, Cloud, Security, Data"
            )

            profile.salary_target = 150000

            profile.timeline_months = 6

            profile.remote_required = True

        else:
            print("Creating Kevin profile...")

            profile = UserProfile(
                name="Kevin",
                current_role=(
                    "Technical Operations Engineer"
                ),
                years_experience=5,
                education=(
                    "Bachelor of Science in Computer Science"
                ),
                skills=(
                    "Python, SQL, APIs, AI Tools, "
                    "Technical Support, Security, "
                    "Customer Operations, Blockchain"
                ),
                target_roles=(
                    "AI, Cloud, Security, Data"
                ),
                salary_target=150000,
                timeline_months=6,
                remote_required=True,
            )

            session.add(profile)

        session.commit()

        print("Profile saved successfully.")

    finally:
        session.close()