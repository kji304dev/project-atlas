"""
Atlas Scoring Engine

This module contains reusable scoring functions used throughout
Project Atlas. Every recommendation produced by Atlas should use
these functions rather than calculating scores independently.
"""

from typing import Iterable


def clamp(value: float, minimum: float = 0.0, maximum: float = 100.0) -> float:
    """Keep a score between the supplied bounds."""
    return max(minimum, min(maximum, value))


def percentage_match(
    user_skills: Iterable[str],
    required_skills: Iterable[str],
) -> float:
    """
    Returns the percentage of required skills the user already has.
    """

    user = {skill.strip().lower() for skill in user_skills}
    required = {skill.strip().lower() for skill in required_skills}

    if not required:
        return 0.0

    matches = len(user.intersection(required))

    return round((matches / len(required)) * 100, 1)


def transition_score(
    match_score: float,
    timeline_months: int,
) -> float:
    """
    Estimate how realistic a career transition is
    within the user's desired timeframe.
    """

    score = match_score

    if timeline_months <= 3:
        score += 10
    elif timeline_months <= 6:
        score += 5

    return clamp(score)


def confidence_score(
    match_score: float,
    market_demand: float,
) -> float:
    """
    Overall confidence in the recommendation.

    Right now this is a weighted average.
    Later this can become a much more sophisticated model.
    """

    score = (match_score * 0.7) + (market_demand * 0.3)

    return round(clamp(score), 1)