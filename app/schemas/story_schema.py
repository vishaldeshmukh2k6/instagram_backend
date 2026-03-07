from app.schemas.user_schema import user_basic_schema

def story_schema(story):
    return {
        'id': story.id,
        'user_id': story.user_id,
        'image_url': story.image_url,
        'created_at': story.created_at.isoformat() if story.created_at else None,
        'expires_at': story.expires_at.isoformat() if story.expires_at else None,
        'author': user_basic_schema(story.author)
    }
