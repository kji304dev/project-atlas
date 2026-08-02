from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class JobSkill(Base):
    """
    Links jobs to skills.
    """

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