from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class CareerSkill(Base):

    __tablename__ = "career_skills"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    career_id: Mapped[int] = mapped_column(
        ForeignKey("career_paths.id"),
        nullable=False
    )

    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id"),
        nullable=False
    )