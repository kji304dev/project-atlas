from sqlalchemy import ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class JobSkill(Base):

    __tablename__ = "job_skills"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    job_id: Mapped[int] = mapped_column(
        ForeignKey("job_postings.id"),
        nullable=False
    )

    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id"),
        nullable=False
    )

    confidence: Mapped[float] = mapped_column(
        Float,
        default=1.0
    )