from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class UserEvidence(Base):

    __tablename__ = "user_evidence"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    evidence_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )