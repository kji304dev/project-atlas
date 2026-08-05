from app.core.database import SessionLocal

from app.models.user_profile import UserProfile
from app.models.career_path import CareerPath
from app.models.career_skill import CareerSkill
from app.models.skill import Skill


def normalize_skills(skill_text):

    return [
        skill.strip().lower()
        for skill in skill_text.split(",")
    ]


def get_skill_gaps(
    user_skills,
    required_skills
):

    gaps = []

    for skill in required_skills:

        if skill.lower() not in user_skills:
            gaps.append(skill)

    return gaps



def generate_recommendations():

    session = SessionLocal()

    try:

        user = (
            session.query(UserProfile)
            .first()
        )

        if not user:

            print(
                "No user profile found."
            )

            return


        user_skills = normalize_skills(
            user.skills
        )


        careers = (
            session.query(CareerPath)
            .all()
        )


        recommendations = []


        for career in careers:


            career_skills = (

                session.query(Skill.name)

                .join(
                    CareerSkill,
                    Skill.id ==
                    CareerSkill.skill_id
                )

                .filter(
                    CareerSkill.career_id ==
                    career.id
                )

                .all()

            )


            required_skills = [
                skill[0]
                for skill in career_skills
            ]


            gaps = get_skill_gaps(
                user_skills,
                required_skills
            )


            # Temporary score connection
            # Will connect directly later

            score = 0


            recommendations.append(
                {
                    "career": career.name,
                    "score": score,
                    "gaps": gaps
                }
            )


        print("\nAtlas Career Recommendations")
        print("=" * 50)


        for rec in recommendations:

            print(
                f"\n{rec['career']}"
            )

            print(
                f"Skill Gaps: {', '.join(rec['gaps'])}"
            )


    finally:

        session.close()