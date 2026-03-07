from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.close_friend_model import CloseFriend
from app.models.user_model import User
from app.schemas.user_schema import user_basic_schema

close_friend_bp = Blueprint('close_friend', __name__, url_prefix='/api/close-friends')

@close_friend_bp.route('/<int:friend_id>', methods=['POST'])
@jwt_required()
def add_close_friend(friend_id):
    user_id = int(get_jwt_identity())
    
    existing = CloseFriend.query.filter_by(user_id=user_id, friend_id=friend_id).first()
    if existing:
        return jsonify({'status': 'error', 'message': 'Already in close friends'}), 400
    
    cf = CloseFriend(user_id=user_id, friend_id=friend_id)
    db.session.add(cf)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Added to close friends'}), 200

@close_friend_bp.route('/<int:friend_id>', methods=['DELETE'])
@jwt_required()
def remove_close_friend(friend_id):
    user_id = int(get_jwt_identity())
    
    cf = CloseFriend.query.filter_by(user_id=user_id, friend_id=friend_id).first()
    if not cf:
        return jsonify({'status': 'error', 'message': 'Not in close friends'}), 404
    
    db.session.delete(cf)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Removed from close friends'}), 200

@close_friend_bp.route('', methods=['GET'])
@jwt_required()
def get_close_friends():
    user_id = int(get_jwt_identity())
    
    close_friends = CloseFriend.query.filter_by(user_id=user_id).all()
    friends = [User.query.get(cf.friend_id) for cf in close_friends]
    
    return jsonify({'status': 'success', 'data': [user_basic_schema(f) for f in friends if f], 'message': 'Close friends retrieved'}), 200
