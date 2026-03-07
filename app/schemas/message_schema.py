from app.schemas.user_schema import user_basic_schema

def message_schema(message):
    return {
        'id': message.id,
        'sender_id': message.sender_id,
        'receiver_id': message.receiver_id,
        'content': message.content,
        'is_read': message.is_read,
        'created_at': message.created_at.isoformat() if message.created_at else None,
        'sender': user_basic_schema(message.sender),
        'receiver': user_basic_schema(message.receiver)
    }
