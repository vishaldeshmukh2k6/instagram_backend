from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.extensions import db
from app.models.hashtag_model import Hashtag, PostHashtag
from app.models.post_model import Post
from app.schemas.post_schema import post_schema

hashtag_bp = Blueprint('hashtag', __name__, url_prefix='/api/hashtags')

@hashtag_bp.route('/<string:name>/posts', methods=['GET'])
@jwt_required()
def get_hashtag_posts(name):
    hashtag = Hashtag.query.filter_by(name=name).first()
    
    if not hashtag:
        return jsonify({'status': 'error', 'message': 'Hashtag not found'}), 404
    
    post_hashtags = PostHashtag.query.filter_by(hashtag_id=hashtag.id).all()
    posts = [Post.query.get(ph.post_id) for ph in post_hashtags]
    
    return jsonify({'status': 'success', 'data': [post_schema(p) for p in posts if p], 'message': 'Posts retrieved'}), 200

@hashtag_bp.route('/trending', methods=['GET'])
@jwt_required()
def get_trending_hashtags():
    hashtags = Hashtag.query.order_by(Hashtag.post_count.desc()).limit(20).all()
    
    return jsonify({'status': 'success', 'data': [
        {'id': h.id, 'name': h.name, 'post_count': h.post_count} for h in hashtags
    ], 'message': 'Trending hashtags retrieved'}), 200
