from app.extensions import db
from app.models.user_model import User
from app.models.follow_model import Follow

def get_user_by_id(user_id):
    return User.query.get(user_id)

def get_user_by_username(username):
    return User.query.filter_by(username=username).first()

def update_user_profile(user_id, **kwargs):
    user = User.query.get(user_id)
    if not user:
        return None
    
    for key, value in kwargs.items():
        if hasattr(user, key) and value is not None:
            setattr(user, key, value)
    
    db.session.commit()
    return user

def follow_user(follower_id, following_id):
    if follower_id == following_id:
        return None, 'Cannot follow yourself'
    
    existing = Follow.query.filter_by(follower_id=follower_id, following_id=following_id).first()
    if existing:
        return None, 'Already following'
    
    follow = Follow(follower_id=follower_id, following_id=following_id)
    db.session.add(follow)
    db.session.commit()
    return follow, None

def unfollow_user(follower_id, following_id):
    follow = Follow.query.filter_by(follower_id=follower_id, following_id=following_id).first()
    if not follow:
        return False
    
    db.session.delete(follow)
    db.session.commit()
    return True

def get_followers(user_id):
    follows = Follow.query.filter_by(following_id=user_id).all()
    return [User.query.get(f.follower_id) for f in follows]

def get_following(user_id):
    follows = Follow.query.filter_by(follower_id=user_id).all()
    return [User.query.get(f.following_id) for f in follows]
