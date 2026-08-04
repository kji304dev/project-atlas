from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class UserProfile(Base):
    """
    Represents a person's career profile.
    """

    __tablename__ = "user_profiles"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    current_role: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    years_experience: Mapped[int] = mapped_column(
        nullable=False
    )

    education: Mapped[str] = mapped_column(
        String(200),
        nullable=True
    )

    skills: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    target_roles: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    salary_target: Mapped[int] = mapped_column(
        nullable=True
    )

    timeline_months: Mapped[int] = mapped_column(
        nullable=True
    )

    remote_required: Mapped[bool] = mapped_column(
        default=True
    )