from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class CareerPath(Base):
    """
    Represents a possible career transition path.
    """

    __tablename__ = "career_paths"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        unique=True
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    typical_timeline_months: Mapped[int] = mapped_column(
        nullable=True
    )

    salary_range: Mapped[str] = mapped_column(
        String(100),
        nullable=True
    )