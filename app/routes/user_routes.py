from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.user_service import get_user_by_id, get_user_by_username, update_user_profile, follow_user, unfollow_user, get_followers, get_following
from app.services.follow_service import is_following, get_followers_count, get_following_count
from app.services.notification_service import create_notification
from app.schemas.user_schema import user_schema, user_basic_schema
from app.utils.file_upload import save_file

user_bp = Blueprint('user', __name__, url_prefix='/api/users')

@user_bp.route('/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    current_user_id = int(get_jwt_identity())
    user = get_user_by_id(user_id)
    
    if not user:
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    
    data = user_schema(user)
    data['followers_count'] = get_followers_count(user_id)
    data['following_count'] = get_following_count(user_id)
    data['is_following'] = is_following(current_user_id, user_id)
    
    return jsonify({'status': 'success', 'data': data, 'message': 'User retrieved'}), 200

@user_bp.route('/username/<username>', methods=['GET'])
@jwt_required()
def get_user_by_username_route(username):
    current_user_id = int(get_jwt_identity())
    user = get_user_by_username(username)
    
    if not user:
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    
    data = user_schema(user)
    data['followers_count'] = get_followers_count(user.id)
    data['following_count'] = get_following_count(user.id)
    data['is_following'] = is_following(current_user_id, user.id)
    
    return jsonify({'status': 'success', 'data': data, 'message': 'User retrieved'}), 200

@user_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    user = update_user_profile(user_id, **data)
    
    if not user:
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    
    return jsonify({'status': 'success', 'data': user_schema(user), 'message': 'Profile updated'}), 200

@user_bp.route('/avatar', methods=['POST'])
@jwt_required()
def upload_avatar():
    user_id = int(get_jwt_identity())
    
    if 'avatar' not in request.files:
        return jsonify({'status': 'error', 'message': 'No file provided'}), 400
    
    file = request.files['avatar']
    filename = save_file(file, 'uploads/avatars')
    
    if not filename:
        return jsonify({'status': 'error', 'message': 'Invalid file'}), 400
    
    user = update_user_profile(user_id, avatar=f'/uploads/avatars/{filename}')
    
    return jsonify({'status': 'success', 'data': user_schema(user), 'message': 'Avatar uploaded'}), 200

@user_bp.route('/<int:user_id>/follow', methods=['POST'])
@jwt_required()
def follow(user_id):
    follower_id = get_jwt_identity()
    follow, error = follow_user(follower_id, user_id)
    
    if error:
        return jsonify({'status': 'error', 'message': error}), 400
    
    create_notification(user_id, follower_id, 'follow')
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'User followed'}), 200

@user_bp.route('/<int:user_id>/unfollow', methods=['POST'])
@jwt_required()
def unfollow(user_id):
    follower_id = get_jwt_identity()
    success = unfollow_user(follower_id, user_id)
    
    if not success:
        return jsonify({'status': 'error', 'message': 'Not following'}), 400
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'User unfollowed'}), 200

@user_bp.route('/<int:user_id>/followers', methods=['GET'])
@jwt_required()
def get_user_followers(user_id):
    followers = get_followers(user_id)
    return jsonify({'status': 'success', 'data': [user_basic_schema(u) for u in followers], 'message': 'Followers retrieved'}), 200

@user_bp.route('/<int:user_id>/following', methods=['GET'])
@jwt_required()
def get_user_following(user_id):
    following = get_following(user_id)
    return jsonify({'status': 'success', 'data': [user_basic_schema(u) for u in following], 'message': 'Following retrieved'}), 200
