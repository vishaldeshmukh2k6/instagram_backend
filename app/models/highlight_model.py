from app.extensions import db
from datetime import datetime

class Highlight(db.Model):
    __tablename__ = 'highlights'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    cover_image = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    stories = db.relationship('HighlightStory', backref='highlight', cascade='all, delete-orphan')

class HighlightStory(db.Model):
    __tablename__ = 'highlight_stories'
    
    id = db.Column(db.Integer, primary_key=True)
    highlight_id = db.Column(db.Integer, db.ForeignKey('highlights.id'), nullable=False)
    story_id = db.Column(db.Integer, db.ForeignKey('stories.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
