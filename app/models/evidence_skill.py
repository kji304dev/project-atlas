from sqlalchemy import ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class EvidenceSkill(Base):

    __tablename__ = "evidence_skills"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    evidence_id: Mapped[int] = mapped_column(
        ForeignKey("user_evidence.id"),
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