def user_schema(user):
    return {
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'full_name': user.full_name,
        'bio': user.bio,
        'avatar': user.avatar,
        'created_at': user.created_at.isoformat() if user.created_at else None
    }

def user_basic_schema(user):
    return {
        'id': user.id,
        'username': user.username,
        'full_name': user.full_name,
        'avatar': user.avatar
    }
