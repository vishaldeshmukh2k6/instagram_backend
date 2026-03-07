from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.post_service import like_post, unlike_post, get_post_likes_count, get_post_likes, get_post_by_id
from app.services.notification_service import create_notification
from app.schemas.user_schema import user_basic_schema

like_bp = Blueprint('like', __name__, url_prefix='/api/likes')

@like_bp.route('/post/<int:post_id>', methods=['POST'])
@jwt_required()
def like(post_id):
    user_id = int(get_jwt_identity())
    like, error = like_post(post_id, user_id)
    
    if error:
        return jsonify({'status': 'error', 'message': error}), 400
    
    post = get_post_by_id(post_id)
    if post:
        create_notification(post.user_id, user_id, 'like', post_id)
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Post liked'}), 200

@like_bp.route('/post/<int:post_id>', methods=['DELETE'])
@jwt_required()
def unlike(post_id):
    user_id = int(get_jwt_identity())
    success = unlike_post(post_id, user_id)
    
    if not success:
        return jsonify({'status': 'error', 'message': 'Like not found'}), 404
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Post unliked'}), 200

@like_bp.route('/post/<int:post_id>/count', methods=['GET'])
@jwt_required()
def get_likes_count(post_id):
    count = get_post_likes_count(post_id)
    return jsonify({'status': 'success', 'data': {'count': count}, 'message': 'Likes count retrieved'}), 200

@like_bp.route('/post/<int:post_id>', methods=['GET'])
@jwt_required()
def get_likes(post_id):
    likes = get_post_likes(post_id)
    return jsonify({'status': 'success', 'data': [user_basic_schema(like.user) for like in likes], 'message': 'Likes retrieved'}), 200
