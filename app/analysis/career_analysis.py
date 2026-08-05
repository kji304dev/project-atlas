"""
Atlas Career Analysis Engine

This module combines:
- User profile data
- Career requirements
- Skill matching
- Transition scoring
- Market confidence

and produces structured CareerRecommendation objects.
"""

from datetime import datetime

from app.analysis.models import (
    CareerRecommendation,
    SkillGap,
    UserAnalysis,
)

from app.analysis.scoring import (
    confidence_score,
    percentage_match,
    transition_score,
)

from app.core.database import SessionLocal

from app.models.user_profile import UserProfile
from app.models.career_path import CareerPath
from app.models.career_skill import CareerSkill
from app.models.skill import Skill


def analyze_user(user_id: int = 1) -> UserAnalysis:
    """
    Run a complete career analysis for a user.

    Returns:
        UserAnalysis:
            A structured analysis containing ranked career paths.
    """

    session = SessionLocal()

    try:
        user = session.get(UserProfile, user_id)

        if user is None:
            raise ValueError(
                f"User {user_id} was not found."
            )

        user_skills = [
            skill.strip()
            for skill in user.skills.split(",")
            if skill.strip()
        ]

        recommendations = []

        careers = session.query(CareerPath).all()

        for career in careers:

            required = (
                session.query(Skill)
                .join(
                    CareerSkill,
                    CareerSkill.skill_id == Skill.id
                )
                .filter(
                    CareerSkill.career_id == career.id
                )
                .all()
            )

            required_skills = [
                skill.name
                for skill in required
            ]

            match = percentage_match(
                user_skills,
                required_skills,
            )

            transition = transition_score(
                match,
                user.timeline_months,
            )

            # Placeholder until real labor market data
            # is connected.
            market_demand = 75.0

            confidence = confidence_score(
                match,
                market_demand,
            )

            missing = []

            user_skill_set = {
                skill.lower()
                for skill in user_skills
            }

            for skill in required_skills:

                if skill.lower() not in user_skill_set:

                    missing.append(
                        SkillGap(
                            skill=skill,
                            importance=5,
                            estimated_weeks=3,
                            market_demand=market_demand,
                        )
                    )

            explanation = [
                (
                    f"You currently match "
                    f"{match:.1f}% of required skills."
                ),
                (
                    f"Estimated transition time: "
                    f"{user.timeline_months} months."
                ),
            ]

            recommendations.append(
                CareerRecommendation(
                    career=career.name,
                    match_score=match,
                    transition_score=transition,
                    market_demand=market_demand,
                    salary_fit=80.0,
                    timeline_months=user.timeline_months,
                    confidence=confidence,
                    strengths=[],
                    missing_skills=missing,
                    explanation=explanation,
                )
            )

        recommendations.sort(
            key=lambda recommendation: recommendation.confidence,
            reverse=True,
        )

        if not recommendations:
            raise ValueError(
                "No career recommendations were generated."
            )

        return UserAnalysis(
            recommendations=recommendations,
            top_recommendation=recommendations[0],
            generated_at=datetime.now().isoformat(),
        )

    finally:
        session.close()