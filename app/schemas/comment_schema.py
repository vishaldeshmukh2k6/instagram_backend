from app.schemas.user_schema import user_basic_schema

def comment_schema(comment):
    return {
        'id': comment.id,
        'post_id': comment.post_id,
        'user_id': comment.user_id,
        'content': comment.content,
        'parent_id': comment.parent_id,
        'created_at': comment.created_at.isoformat() if comment.created_at else None,
        'author': user_basic_schema(comment.author)
    }
