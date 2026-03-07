from app.models.post_model import Post
from app.models.follow_model import Follow

def get_user_feed(user_id, page=1, per_page=20):
    following_ids = [f.following_id for f in Follow.query.filter_by(follower_id=user_id).all()]
    following_ids.append(user_id)
    
    posts = Post.query.filter(Post.user_id.in_(following_ids)).order_by(Post.created_at.desc())
    return posts.paginate(page=page, per_page=per_page, error_out=False)

def get_explore_posts(user_id, page=1, per_page=20):
    following_ids = [f.following_id for f in Follow.query.filter_by(follower_id=user_id).all()]
    following_ids.append(user_id)
    
    posts = Post.query.filter(~Post.user_id.in_(following_ids)).order_by(Post.created_at.desc())
    return posts.paginate(page=page, per_page=per_page, error_out=False)
