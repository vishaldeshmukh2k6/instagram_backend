from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.message_model import Message
from app.schemas.message_schema import message_schema
from sqlalchemy import or_, and_

chat_bp = Blueprint('chat', __name__, url_prefix='/api/chat')

@chat_bp.route('/send', methods=['POST'])
@jwt_required()
def send_message():
    sender_id = get_jwt_identity()
    data = request.get_json()
    
    message = Message(
        sender_id=sender_id,
        receiver_id=data.get('receiver_id'),
        content=data.get('content')
    )
    db.session.add(message)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': message_schema(message), 'message': 'Message sent'}), 201

@chat_bp.route('/history/<int:user_id>', methods=['GET'])
@jwt_required()
def get_chat_history(user_id):
    current_user_id = int(get_jwt_identity())
    
    messages = Message.query.filter(
        or_(
            and_(Message.sender_id == current_user_id, Message.receiver_id == user_id),
            and_(Message.sender_id == user_id, Message.receiver_id == current_user_id)
        )
    ).order_by(Message.created_at.asc()).all()
    
    return jsonify({'status': 'success', 'data': [message_schema(m) for m in messages], 'message': 'Chat history retrieved'}), 200

@chat_bp.route('/conversations', methods=['GET'])
@jwt_required()
def get_conversations():
    user_id = int(get_jwt_identity())
    
    messages = Message.query.filter(
        or_(Message.sender_id == user_id, Message.receiver_id == user_id)
    ).order_by(Message.created_at.desc()).all()
    
    conversations = {}
    for msg in messages:
        other_user_id = msg.receiver_id if msg.sender_id == user_id else msg.sender_id
        if other_user_id not in conversations:
            conversations[other_user_id] = message_schema(msg)
    
    return jsonify({'status': 'success', 'data': list(conversations.values()), 'message': 'Conversations retrieved'}), 200

@chat_bp.route('/mark-read/<int:message_id>', methods=['PUT'])
@jwt_required()
def mark_message_read(message_id):
    user_id = int(get_jwt_identity())
    message = Message.query.get(message_id)
    
    if not message or message.receiver_id != user_id:
        return jsonify({'status': 'error', 'message': 'Message not found'}), 404
    
    message.is_read = True
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Message marked as read'}), 200
