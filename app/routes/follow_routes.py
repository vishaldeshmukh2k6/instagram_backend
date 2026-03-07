from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.user_service import follow_user, unfollow_user
from app.services.notification_service import create_notification

follow_bp = Blueprint('follow', __name__, url_prefix='/api/follow')

@follow_bp.route('/<int:user_id>', methods=['POST'])
@jwt_required()
def follow(user_id):
    follower_id = get_jwt_identity()
    follow, error = follow_user(follower_id, user_id)
    
    if error:
        return jsonify({'status': 'error', 'message': error}), 400
    
    create_notification(user_id, follower_id, 'follow')
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'User followed'}), 200

@follow_bp.route('/<int:user_id>', methods=['DELETE'])
@jwt_required()
def unfollow(user_id):
    follower_id = get_jwt_identity()
    success = unfollow_user(follower_id, user_id)
    
    if not success:
        return jsonify({'status': 'error', 'message': 'Not following'}), 400
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'User unfollowed'}), 200
