from datetime import datetime, timezone
from typing import Optional
from app.extensions import db
from sqlalchemy.orm import Mapped, mapped_column




class Snippet(db.Model):
    __tablename__ = "snippets"

    # primary key
    id: Mapped[int] = mapped_column(db.Integer, primary_key=True)

    # main fields
    title: Mapped[str] = mapped_column(db.String(255), index=True)
    snippet_code: Mapped[str] = mapped_column(db.Text)
    corrected_code: Mapped[Optional[str]] = mapped_column(db.Text)
    language: Mapped[str] = mapped_column(db.String(64))
    description: Mapped[Optional[str]] = mapped_column(db.Text)
    tags: Mapped[Optional[list[str]]] = mapped_column(db.JSON)
    explanation: Mapped[Optional[str]] = mapped_column(db.Text)
    suggestions: Mapped[Optional[list]] = mapped_column(db.JSON)
    is_public: Mapped[bool] = mapped_column(db.Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(db.DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    def __repr__(self) -> str:
        return f"<Snippet id={self.id!r} title={self.title!r} language={self.language!r}>"
    
    # convert snippet to plain dictionary
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "snippet_code": self.snippet_code,
            "corrected_code": self.corrected_code,
            "language": self.language,
            "description": self.description,
            "tags": self.tags,
            "explanation": self.explanation,
            "suggestions": self.suggestions,
            "is_public": self.is_public,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }