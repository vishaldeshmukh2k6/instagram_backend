from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.story_model import Story
from app.models.follow_model import Follow
from app.schemas.story_schema import story_schema
from app.utils.file_upload import save_file
from datetime import datetime

story_bp = Blueprint('story', __name__, url_prefix='/api/stories')

@story_bp.route('', methods=['POST'])
@jwt_required()
def create():
    user_id = int(get_jwt_identity())
    
    if 'image' not in request.files:
        return jsonify({'status': 'error', 'message': 'No image provided'}), 400
    
    file = request.files['image']
    filename = save_file(file, 'uploads/stories')
    
    if not filename:
        return jsonify({'status': 'error', 'message': 'Invalid file'}), 400
    
    story = Story(user_id=user_id, image_url=f'/uploads/stories/{filename}')
    db.session.add(story)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': story_schema(story), 'message': 'Story created'}), 201

@story_bp.route('/<int:story_id>', methods=['GET'])
@jwt_required()
def get_story(story_id):
    story = Story.query.get(story_id)
    
    if not story or story.expires_at < datetime.utcnow():
        return jsonify({'status': 'error', 'message': 'Story not found'}), 404
    
    return jsonify({'status': 'success', 'data': story_schema(story), 'message': 'Story retrieved'}), 200

@story_bp.route('/user/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user_stories(user_id):
    stories = Story.query.filter(Story.user_id == user_id, Story.expires_at > datetime.utcnow()).order_by(Story.created_at.desc()).all()
    return jsonify({'status': 'success', 'data': [story_schema(s) for s in stories], 'message': 'Stories retrieved'}), 200

@story_bp.route('/feed', methods=['GET'])
@jwt_required()
def get_stories_feed():
    user_id = int(get_jwt_identity())
    following_ids = [f.following_id for f in Follow.query.filter_by(follower_id=user_id).all()]
    following_ids.append(user_id)
    
    stories = Story.query.filter(Story.user_id.in_(following_ids), Story.expires_at > datetime.utcnow()).order_by(Story.created_at.desc()).all()
    return jsonify({'status': 'success', 'data': [story_schema(s) for s in stories], 'message': 'Stories feed retrieved'}), 200

@story_bp.route('/<int:story_id>', methods=['DELETE'])
@jwt_required()
def delete_story(story_id):
    user_id = int(get_jwt_identity())
    story = Story.query.get(story_id)
    
    if not story or story.user_id != user_id:
        return jsonify({'status': 'error', 'message': 'Story not found or unauthorized'}), 404
    
    db.session.delete(story)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Story deleted'}), 200
