from app.core.database import SessionLocal

from app.models.user_profile import UserProfile
from app.models.career_path import CareerPath
from app.models.career_skill import CareerSkill
from app.models.skill import Skill
from app.models.job_skill import JobSkill


def normalize_skills(skill_text):

    return [
        skill.strip().lower()
        for skill in skill_text.split(",")
    ]


def calculate_skill_match(
    user_skills,
    required_skills
):

    if not required_skills:
        return 0

    matches = 0

    for skill in required_skills:

        if skill.lower() in user_skills:
            matches += 1

    return round(
        matches / len(required_skills) * 100
    )


def calculate_market_demand(
    session,
    required_skills
):

    if not required_skills:
        return 0

    scores = []

    total_jobs = (
        session.query(JobSkill.job_id)
        .distinct()
        .count()
    )

    for skill in required_skills:

        count = (
            session.query(JobSkill)
            .join(
                Skill,
                Skill.id == JobSkill.skill_id
            )
            .filter(
                Skill.name == skill
            )
            .count()
        )

        if total_jobs:
            scores.append(
                (count / total_jobs) * 100
            )


    if not scores:
        return 0


    return round(
        sum(scores) / len(scores)
    )


def calculate_timeline_score(
    user_months,
    career_months
):

    if career_months <= user_months:
        return 100

    return 60



def calculate_salary_score(
    target_salary,
    salary_range
):

    if "$150k" in salary_range:
        return 100

    if "$120k" in salary_range:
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


        print("\nAtlas Transition Scores")
        print("=" * 50)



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


            skill_match = calculate_skill_match(
                user_skills,
                required_skills
            )


            demand = calculate_market_demand(
                session,
                required_skills
            )


            timeline = calculate_timeline_score(
                user.timeline_months,
                career.typical_timeline_months
            )


            salary = calculate_salary_score(
                user.salary_target,
                career.salary_range
            )


            final_score = calculate_transition_score(
                skill_match,
                demand,
                timeline,
                salary
            )


            print(
                f"\n{career.name}"
            )

            print(
                f"Skill Match: {skill_match}%"
            )

            print(
                f"Market Demand: {demand}%"
            )

            print(
                f"Timeline Fit: {timeline}%"
            )

            print(
                f"Salary Fit: {salary}%"
            )

            print(
                f"Transition Score: {final_score}%"
            )


    finally:

        session.close()