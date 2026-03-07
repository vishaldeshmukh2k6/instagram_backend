from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.archive_model import ArchivedPost
from app.models.post_model import Post
from app.schemas.post_schema import post_schema

archive_bp = Blueprint('archive', __name__, url_prefix='/api/archive')

@archive_bp.route('/post/<int:post_id>', methods=['POST'])
@jwt_required()
def archive_post(post_id):
    user_id = int(get_jwt_identity())
    post = Post.query.get(post_id)
    
    if not post or post.user_id != user_id:
        return jsonify({'status': 'error', 'message': 'Post not found'}), 404
    
    existing = ArchivedPost.query.filter_by(user_id=user_id, post_id=post_id).first()
    if existing:
        return jsonify({'status': 'error', 'message': 'Already archived'}), 400
    
    archive = ArchivedPost(user_id=user_id, post_id=post_id)
    db.session.add(archive)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Post archived'}), 200

@archive_bp.route('/post/<int:post_id>', methods=['DELETE'])
@jwt_required()
def unarchive_post(post_id):
    user_id = int(get_jwt_identity())
    
    archive = ArchivedPost.query.filter_by(user_id=user_id, post_id=post_id).first()
    if not archive:
        return jsonify({'status': 'error', 'message': 'Post not archived'}), 404
    
    db.session.delete(archive)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Post unarchived'}), 200

@archive_bp.route('', methods=['GET'])
@jwt_required()
def get_archived_posts():
    user_id = int(get_jwt_identity())
    
    archives = ArchivedPost.query.filter_by(user_id=user_id).all()
    posts = [Post.query.get(a.post_id) for a in archives]
    
    return jsonify({'status': 'success', 'data': [post_schema(p) for p in posts if p], 'message': 'Archived posts retrieved'}), 200
