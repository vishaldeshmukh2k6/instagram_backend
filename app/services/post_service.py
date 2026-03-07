from app.extensions import db
from app.models.post_model import Post
from app.models.like_model import Like

def create_post(user_id, image_url, caption=None):
    post = Post(user_id=user_id, image_url=image_url, caption=caption)
    db.session.add(post)
    db.session.commit()
    return post

def get_post_by_id(post_id):
    return Post.query.get(post_id)

def update_post(post_id, user_id, caption):
    post = Post.query.get(post_id)
    if not post or post.user_id != user_id:
        return None
    
    post.caption = caption
    db.session.commit()
    return post

def delete_post(post_id, user_id):
    post = Post.query.get(post_id)
    if not post or post.user_id != user_id:
        return False
    
    db.session.delete(post)
    db.session.commit()
    return True

def get_user_posts(user_id):
    return Post.query.filter_by(user_id=user_id).order_by(Post.created_at.desc()).all()

def like_post(post_id, user_id):
    existing = Like.query.filter_by(post_id=post_id, user_id=user_id).first()
    if existing:
        return None, 'Already liked'
    
    like = Like(post_id=post_id, user_id=user_id)
    db.session.add(like)
    db.session.commit()
    return like, None

def unlike_post(post_id, user_id):
    like = Like.query.filter_by(post_id=post_id, user_id=user_id).first()
    if not like:
        return False
    
    db.session.delete(like)
    db.session.commit()
    return True

def get_post_likes_count(post_id):
    return Like.query.filter_by(post_id=post_id).count()

def get_post_likes(post_id):
    return Like.query.filter_by(post_id=post_id).all()
