from sqlalchemy import ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class CapabilitySkill(Base):

    __tablename__ = "capability_skills"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    capability_id: Mapped[int] = mapped_column(
        ForeignKey("capabilities.id"),
        nullable=False
    )

    skill_id: Mapped[int] = mapped_column(
        ForeignKey("skills.id"),
        nullable=False
    )

    importance: Mapped[float] = mapped_column(
        Float,
        default=1.0
    )