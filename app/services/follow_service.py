from app.models.follow_model import Follow

def is_following(follower_id, following_id):
    return Follow.query.filter_by(follower_id=follower_id, following_id=following_id).first() is not None

def get_followers_count(user_id):
    return Follow.query.filter_by(following_id=user_id).count()

def get_following_count(user_id):
    return Follow.query.filter_by(follower_id=user_id).count()
