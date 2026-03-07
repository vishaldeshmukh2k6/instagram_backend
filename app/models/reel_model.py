from app.extensions import db
from datetime import datetime

class Reel(db.Model):
    __tablename__ = 'reels'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    video_url = db.Column(db.String(255), nullable=False)
    thumbnail_url = db.Column(db.String(255))
    caption = db.Column(db.Text)
    audio_name = db.Column(db.String(100))
    views_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    author = db.relationship('User', backref='reels')
    likes = db.relationship('ReelLike', backref='reel', lazy='dynamic', cascade='all, delete-orphan')
    comments = db.relationship('ReelComment', backref='reel', lazy='dynamic', cascade='all, delete-orphan')

class ReelLike(db.Model):
    __tablename__ = 'reel_likes'
    
    id = db.Column(db.Integer, primary_key=True)
    reel_id = db.Column(db.Integer, db.ForeignKey('reels.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('reel_id', 'user_id', name='unique_reel_like'),)

class ReelComment(db.Model):
    __tablename__ = 'reel_comments'
    
    id = db.Column(db.Integer, primary_key=True)
    reel_id = db.Column(db.Integer, db.ForeignKey('reels.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    author = db.relationship('User')
