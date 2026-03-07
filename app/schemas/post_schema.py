from app.schemas.user_schema import user_basic_schema

def post_schema(post):
    return {
        'id': post.id,
        'user_id': post.user_id,
        'caption': post.caption,
        'image_url': post.image_url,
        'likes_count': post.likes.count(),
        'comments_count': post.comments.count(),
        'created_at': post.created_at.isoformat() if post.created_at else None,
        'author': user_basic_schema(post.author)
    }
