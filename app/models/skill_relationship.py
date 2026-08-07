from datetime import datetime

from sqlalchemy import ForeignKey, Float, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class SkillRelationship(Base):
    """
    Stores relationships between pairs of skills discovered
    from real job postings.

    Example:
        Python <-> SQL
        co_occurrence_count = 842
        relationship_strength = 0.84
    """

    __tablename__ = "skill_relationships"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    skill_a_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id"),
        nullable=False
    )

    skill_b_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id"),
        nullable=False
    )

    co_occurrence_count: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    relationship_strength: Mapped[float] = mapped_column(
        Float,
        default=0.0
    )

    last_updated: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow
    )