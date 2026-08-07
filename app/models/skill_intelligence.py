from sqlalchemy import Float

from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class SkillIntelligence(Base):

    __tablename__ = "skill_intelligence"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    skill_id: Mapped[int] = mapped_column()

    job_count: Mapped[int] = mapped_column(
        default=0
    )

    career_count: Mapped[int] = mapped_column(
        default=0
    )

    relationship_count: Mapped[int] = mapped_column(
        default=0
    )

    intelligence_score: Mapped[float] = mapped_column(
        Float,
        default=0.0
    )