from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.notification_service import get_user_notifications, mark_notification_read, mark_all_notifications_read
from app.schemas.user_schema import user_basic_schema

notification_bp = Blueprint('notification', __name__, url_prefix='/api/notifications')

@notification_bp.route('', methods=['GET'])
@jwt_required()
def get_notifications():
    user_id = int(get_jwt_identity())
    notifications = get_user_notifications(user_id)
    
    data = []
    for notif in notifications:
        data.append({'id': notif.id, 'type': notif.type, 'post_id': notif.post_id, 'is_read': notif.is_read, 'created_at': notif.created_at.isoformat() if notif.created_at else None, 'actor': user_basic_schema(notif.actor)})
    
    return jsonify({'status': 'success', 'data': data, 'message': 'Notifications retrieved'}), 200

@notification_bp.route('/<int:notification_id>/read', methods=['PUT'])
@jwt_required()
def mark_read(notification_id):
    user_id = int(get_jwt_identity())
    success = mark_notification_read(notification_id, user_id)
    
    if not success:
        return jsonify({'status': 'error', 'message': 'Notification not found'}), 404
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Notification marked as read'}), 200

@notification_bp.route('/read-all', methods=['PUT'])
@jwt_required()
def mark_all_read():
    user_id = int(get_jwt_identity())
    mark_all_notifications_read(user_id)
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'All notifications marked as read'}), 200
