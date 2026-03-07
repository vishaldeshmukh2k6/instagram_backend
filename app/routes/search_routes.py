from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.models.user_model import User
from app.models.hashtag_model import Hashtag
from app.schemas.user_schema import user_basic_schema

search_bp = Blueprint('search', __name__, url_prefix='/api/search')

@search_bp.route('/users', methods=['GET'])
@jwt_required()
def search_users():
    query = request.args.get('q', '')
    
    users = User.query.filter(
        (User.username.ilike(f'%{query}%')) | (User.full_name.ilike(f'%{query}%'))
    ).limit(20).all()
    
    return jsonify({'status': 'success', 'data': [user_basic_schema(u) for u in users], 'message': 'Users found'}), 200

@search_bp.route('/hashtags', methods=['GET'])
@jwt_required()
def search_hashtags():
    query = request.args.get('q', '')
    
    hashtags = Hashtag.query.filter(Hashtag.name.ilike(f'%{query}%')).order_by(Hashtag.post_count.desc()).limit(20).all()
    
    return jsonify({'status': 'success', 'data': [
        {'id': h.id, 'name': h.name, 'post_count': h.post_count} for h in hashtags
    ], 'message': 'Hashtags found'}), 200
