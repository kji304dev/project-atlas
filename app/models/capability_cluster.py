from sqlalchemy import Float, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class CapabilityCluster(Base):

    __tablename__ = "capability_clusters"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    name: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    strength: Mapped[float] = mapped_column(
        Float,
        default=0.0
    )

    job_count: Mapped[int] = mapped_column(
        default=0
    )

    skill_count: Mapped[int] = mapped_column(
        default=0
    )