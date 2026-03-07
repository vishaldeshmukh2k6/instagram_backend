from app.extensions import db
from app.models.comment_model import Comment

def create_comment(post_id, user_id, content, parent_id=None):
    comment = Comment(post_id=post_id, user_id=user_id, content=content, parent_id=parent_id)
    db.session.add(comment)
    db.session.commit()
    return comment

def get_comment_by_id(comment_id):
    return Comment.query.get(comment_id)

def update_comment(comment_id, user_id, content):
    comment = Comment.query.get(comment_id)
    if not comment or comment.user_id != user_id:
        return None
    
    comment.content = content
    db.session.commit()
    return comment

def delete_comment(comment_id, user_id):
    comment = Comment.query.get(comment_id)
    if not comment or comment.user_id != user_id:
        return False
    
    db.session.delete(comment)
    db.session.commit()
    return True

def get_post_comments(post_id):
    return Comment.query.filter_by(post_id=post_id, parent_id=None).order_by(Comment.created_at.desc()).all()

def get_comment_replies(comment_id):
    return Comment.query.filter_by(parent_id=comment_id).order_by(Comment.created_at.asc()).all()
