from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.comment_service import create_comment, get_comment_by_id, update_comment, delete_comment, get_post_comments, get_comment_replies
from app.services.post_service import get_post_by_id
from app.services.notification_service import create_notification
from app.schemas.comment_schema import comment_schema

comment_bp = Blueprint('comment', __name__, url_prefix='/api/comments')

@comment_bp.route('/post/<int:post_id>', methods=['POST'])
@jwt_required()
def create(post_id):
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    comment = create_comment(post_id, user_id, data.get('content'), data.get('parent_id'))
    
    post = get_post_by_id(post_id)
    if post:
        create_notification(post.user_id, user_id, 'comment', post_id)
    
    return jsonify({'status': 'success', 'data': comment_schema(comment), 'message': 'Comment created'}), 201

@comment_bp.route('/<int:comment_id>', methods=['GET'])
@jwt_required()
def get_comment(comment_id):
    comment = get_comment_by_id(comment_id)
    
    if not comment:
        return jsonify({'status': 'error', 'message': 'Comment not found'}), 404
    
    return jsonify({'status': 'success', 'data': comment_schema(comment), 'message': 'Comment retrieved'}), 200

@comment_bp.route('/<int:comment_id>', methods=['PUT'])
@jwt_required()
def update(comment_id):
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    comment = update_comment(comment_id, user_id, data.get('content'))
    
    if not comment:
        return jsonify({'status': 'error', 'message': 'Comment not found or unauthorized'}), 404
    
    return jsonify({'status': 'success', 'data': comment_schema(comment), 'message': 'Comment updated'}), 200

@comment_bp.route('/<int:comment_id>', methods=['DELETE'])
@jwt_required()
def delete(comment_id):
    user_id = int(get_jwt_identity())
    success = delete_comment(comment_id, user_id)
    
    if not success:
        return jsonify({'status': 'error', 'message': 'Comment not found or unauthorized'}), 404
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Comment deleted'}), 200

@comment_bp.route('/post/<int:post_id>', methods=['GET'])
@jwt_required()
def get_post_comments_route(post_id):
    comments = get_post_comments(post_id)
    return jsonify({'status': 'success', 'data': [comment_schema(c) for c in comments], 'message': 'Comments retrieved'}), 200

@comment_bp.route('/<int:comment_id>/replies', methods=['GET'])
@jwt_required()
def get_replies(comment_id):
    replies = get_comment_replies(comment_id)
    return jsonify({'status': 'success', 'data': [comment_schema(r) for r in replies], 'message': 'Replies retrieved'}), 200
