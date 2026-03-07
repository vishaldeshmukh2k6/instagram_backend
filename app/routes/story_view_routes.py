from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.story_view_model import StoryView
from app.schemas.user_schema import user_basic_schema

story_view_bp = Blueprint('story_view', __name__, url_prefix='/api/story-views')

@story_view_bp.route('/<int:story_id>', methods=['POST'])
@jwt_required()
def add_story_view(story_id):
    user_id = int(get_jwt_identity())
    
    existing = StoryView.query.filter_by(story_id=story_id, user_id=user_id).first()
    if existing:
        return jsonify({'status': 'success', 'data': {}, 'message': 'Already viewed'}), 200
    
    view = StoryView(story_id=story_id, user_id=user_id)
    db.session.add(view)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Story view recorded'}), 200

@story_view_bp.route('/<int:story_id>', methods=['GET'])
@jwt_required()
def get_story_views(story_id):
    views = StoryView.query.filter_by(story_id=story_id).all()
    
    return jsonify({'status': 'success', 'data': [user_basic_schema(v.viewer) for v in views], 'message': 'Story views retrieved'}), 200
