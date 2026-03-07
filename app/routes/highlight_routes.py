from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.highlight_model import Highlight, HighlightStory

highlight_bp = Blueprint('highlight', __name__, url_prefix='/api/highlights')

@highlight_bp.route('', methods=['POST'])
@jwt_required()
def create_highlight():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    highlight = Highlight(user_id=user_id, title=data.get('title'), cover_image=data.get('cover_image'))
    db.session.add(highlight)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {'id': highlight.id}, 'message': 'Highlight created'}), 201

@highlight_bp.route('/<int:highlight_id>/story/<int:story_id>', methods=['POST'])
@jwt_required()
def add_story_to_highlight(highlight_id, story_id):
    user_id = int(get_jwt_identity())
    highlight = Highlight.query.get(highlight_id)
    
    if not highlight or highlight.user_id != user_id:
        return jsonify({'status': 'error', 'message': 'Highlight not found'}), 404
    
    hs = HighlightStory(highlight_id=highlight_id, story_id=story_id)
    db.session.add(hs)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Story added to highlight'}), 200

@highlight_bp.route('/user/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user_highlights(user_id):
    highlights = Highlight.query.filter_by(user_id=user_id).all()
    
    return jsonify({'status': 'success', 'data': [
        {'id': h.id, 'title': h.title, 'cover_image': h.cover_image} for h in highlights
    ], 'message': 'Highlights retrieved'}), 200

@highlight_bp.route('/<int:highlight_id>', methods=['DELETE'])
@jwt_required()
def delete_highlight(highlight_id):
    user_id = int(get_jwt_identity())
    highlight = Highlight.query.get(highlight_id)
    
    if not highlight or highlight.user_id != user_id:
        return jsonify({'status': 'error', 'message': 'Highlight not found'}), 404
    
    db.session.delete(highlight)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Highlight deleted'}), 200
