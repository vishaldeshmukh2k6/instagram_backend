from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.services.post_service import create_post, get_post_by_id, update_post, delete_post, get_user_posts
from app.services.feed_service import get_user_feed, get_explore_posts
from app.schemas.post_schema import post_schema
from app.utils.file_upload import save_file

post_bp = Blueprint('post', __name__, url_prefix='/api/posts')

@post_bp.route('', methods=['POST'])
@jwt_required()
def create():
    user_id = int(get_jwt_identity())
    
    if 'image' not in request.files:
        return jsonify({'status': 'error', 'message': 'No image provided'}), 400
    
    file = request.files['image']
    filename = save_file(file, 'uploads/posts')
    
    if not filename:
        return jsonify({'status': 'error', 'message': 'Invalid file'}), 400
    
    caption = request.form.get('caption')
    post = create_post(user_id, f'/uploads/posts/{filename}', caption)
    
    return jsonify({'status': 'success', 'data': post_schema(post), 'message': 'Post created'}), 201

@post_bp.route('/<int:post_id>', methods=['GET'])
@jwt_required()
def get_post(post_id):
    post = get_post_by_id(post_id)
    
    if not post:
        return jsonify({'status': 'error', 'message': 'Post not found'}), 404
    
    return jsonify({'status': 'success', 'data': post_schema(post), 'message': 'Post retrieved'}), 200

@post_bp.route('/<int:post_id>', methods=['PUT'])
@jwt_required()
def update(post_id):
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    post = update_post(post_id, user_id, data.get('caption'))
    
    if not post:
        return jsonify({'status': 'error', 'message': 'Post not found or unauthorized'}), 404
    
    return jsonify({'status': 'success', 'data': post_schema(post), 'message': 'Post updated'}), 200

@post_bp.route('/<int:post_id>', methods=['DELETE'])
@jwt_required()
def delete(post_id):
    user_id = int(get_jwt_identity())
    success = delete_post(post_id, user_id)
    
    if not success:
        return jsonify({'status': 'error', 'message': 'Post not found or unauthorized'}), 404
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Post deleted'}), 200

@post_bp.route('/user/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user_posts_route(user_id):
    posts = get_user_posts(user_id)
    return jsonify({'status': 'success', 'data': [post_schema(p) for p in posts], 'message': 'Posts retrieved'}), 200

@post_bp.route('/feed', methods=['GET'])
@jwt_required()
def feed():
    user_id = int(get_jwt_identity())
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    paginated = get_user_feed(user_id, page, per_page)
    
    return jsonify({'status': 'success', 'data': {'posts': [post_schema(p) for p in paginated.items], 'total': paginated.total, 'page': page, 'pages': paginated.pages}, 'message': 'Feed retrieved'}), 200

@post_bp.route('/explore', methods=['GET'])
@jwt_required()
def explore():
    user_id = int(get_jwt_identity())
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    paginated = get_explore_posts(user_id, page, per_page)
    
    return jsonify({'status': 'success', 'data': {'posts': [post_schema(p) for p in paginated.items], 'total': paginated.total, 'page': page, 'pages': paginated.pages}, 'message': 'Explore posts retrieved'}), 200
