from app.core.database import SessionLocal

from app.models.user_profile import UserProfile
from app.models.career_path import CareerPath
from app.models.career_skill import CareerSkill
from app.models.skill import Skill


def normalize_skills(skill_text):
    """
    Convert comma-separated skills into a list.
    """

    return [
        skill.strip().lower()
        for skill in skill_text.split(",")
    ]


def calculate_match(
    user_skills,
    required_skills
):
    """
    Calculate percentage match.
    """

    if not required_skills:
        return 0

    matches = 0

    for skill in required_skills:

        if skill.lower() in user_skills:
            matches += 1

    return round(
        matches / len(required_skills) * 100
    )


def analyze_career_matches():

    session = SessionLocal()

    try:

        user = (
            session.query(UserProfile)
            .first()
        )

        if not user:
            print("No user profile found.")
            return


        user_skills = normalize_skills(
            user.skills
        )


        careers = (
            session.query(CareerPath)
            .all()
        )


        print("\nCareer Match Analysis")
        print("=" * 50)


        for career in careers:

            career_skills = (
                session.query(Skill.name)
                .join(
                    CareerSkill,
                    Skill.id == CareerSkill.skill_id
                )
                .filter(
                    CareerSkill.career_id == career.id
                )
                .all()
            )


            required = [
                skill[0]
                for skill in career_skills
            ]


            score = calculate_match(
                user_skills,
                required
            )


            print(
                f"\n{career.name}"
            )

            print(
                f"Match Score: {score}%"
            )

            print(
                f"Required Skills: {', '.join(required)}"
            )


    finally:

        session.close()