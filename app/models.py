# app/models.py
from datetime import datetime
from app import db

class Note(db.Model):
    """
    Database model representing a single note.
    Includes support for content, creation/update tracking, pinning, and favoriting.
    """
    __tablename__ = 'notes'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False, default="Untitled Note")
    content = db.Column(db.Text, nullable=True)
    
    # Feature flags for organization
    is_pinned = db.Column(db.Boolean, default=False, nullable=False)
    is_favorite = db.Column(db.Boolean, default=False, nullable=False)
    
    # Timestamps (using UTC for standard practice, converted/formatted on the front-end)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<Note {self.id}: {self.title[:20]}>"