from app.core.database import SessionLocal

from app.models.user_profile import UserProfile
from app.models.career_path import CareerPath


def salary_score(
    salary_target,
    career_salary
):
    """
    Simple salary alignment score.
    """

    if salary_target <= 120000:
        return 100

    if "$150k" in career_salary:
        return 100

    if "$120k" in career_salary:
        return 80

    return 60


def timeline_score(
    user_months,
    career_months
):

    if career_months <= user_months:
        return 100

    if career_months == user_months + 1:
        return 80

    return 60


def calculate_transition_score(
    skill_match,
    demand,
    timeline,
    salary
):

    return round(
        (skill_match * .40)
        +
        (demand * .30)
        +
        (timeline * .20)
        +
        (salary * .10)
    )


def analyze_transition_scores():

    session = SessionLocal()

    try:

        user = (
            session.query(UserProfile)
            .first()
        )

        careers = (
            session.query(CareerPath)
            .all()
        )

        print("\nAtlas Transition Scores")
        print("=" * 50)


        for career in careers:

            # Temporary placeholder.
            # We will connect this to the matching engine next.

            skill_match = 70

            demand = 80

            timeline = timeline_score(
                user.timeline_months,
                career.typical_timeline_months
            )

            salary = salary_score(
                user.salary_target,
                career.salary_range
            )


            score = calculate_transition_score(
                skill_match,
                demand,
                timeline,
                salary
            )


            print(
                f"\n{career.name}"
            )

            print(
                f"Transition Score: {score}%"
            )


    finally:

        session.close()