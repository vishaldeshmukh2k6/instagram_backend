from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.saved_post_model import SavedPost
from app.models.post_model import Post
from app.schemas.post_schema import post_schema

saved_bp = Blueprint('saved', __name__, url_prefix='/api/saved')

@saved_bp.route('/post/<int:post_id>', methods=['POST'])
@jwt_required()
def save_post(post_id):
    user_id = int(get_jwt_identity())
    
    existing = SavedPost.query.filter_by(user_id=user_id, post_id=post_id).first()
    if existing:
        return jsonify({'status': 'error', 'message': 'Post already saved'}), 400
    
    saved = SavedPost(user_id=user_id, post_id=post_id)
    db.session.add(saved)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Post saved'}), 200

@saved_bp.route('/post/<int:post_id>', methods=['DELETE'])
@jwt_required()
def unsave_post(post_id):
    user_id = int(get_jwt_identity())
    
    saved = SavedPost.query.filter_by(user_id=user_id, post_id=post_id).first()
    if not saved:
        return jsonify({'status': 'error', 'message': 'Post not saved'}), 404
    
    db.session.delete(saved)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Post unsaved'}), 200

@saved_bp.route('', methods=['GET'])
@jwt_required()
def get_saved_posts():
    user_id = int(get_jwt_identity())
    
    saved_posts = SavedPost.query.filter_by(user_id=user_id).order_by(SavedPost.created_at.desc()).all()
    posts = [Post.query.get(sp.post_id) for sp in saved_posts]
    
    return jsonify({'status': 'success', 'data': [post_schema(p) for p in posts if p], 'message': 'Saved posts retrieved'}), 200
