from dataclasses import dataclass, field


@dataclass
class SkillGap:
    skill: str
    importance: int
    estimated_weeks: int
    market_demand: float


@dataclass
class CareerRecommendation:
    career: str

    match_score: float
    transition_score: float

    market_demand: float

    salary_fit: float

    timeline_months: int

    confidence: float

    strengths: list[str] = field(default_factory=list)

    missing_skills: list[SkillGap] = field(default_factory=list)

    explanation: list[str] = field(default_factory=list)


@dataclass
class UserAnalysis:

    recommendations: list[CareerRecommendation]

    top_recommendation: CareerRecommendation

    generated_at: str