from app.extensions import db
from datetime import datetime

class StoryView(db.Model):
    __tablename__ = 'story_views'
    
    id = db.Column(db.Integer, primary_key=True)
    story_id = db.Column(db.Integer, db.ForeignKey('stories.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    viewer = db.relationship('User')
    
    __table_args__ = (db.UniqueConstraint('story_id', 'user_id', name='unique_story_view'),)
