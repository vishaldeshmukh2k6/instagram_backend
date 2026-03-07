from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.block_model import BlockedUser

block_bp = Blueprint('block', __name__, url_prefix='/api/block')

@block_bp.route('/<int:user_id>', methods=['POST'])
@jwt_required()
def block_user(user_id):
    blocker_id = get_jwt_identity()
    
    if blocker_id == user_id:
        return jsonify({'status': 'error', 'message': 'Cannot block yourself'}), 400
    
    existing = BlockedUser.query.filter_by(blocker_id=blocker_id, blocked_id=user_id).first()
    if existing:
        return jsonify({'status': 'error', 'message': 'Already blocked'}), 400
    
    block = BlockedUser(blocker_id=blocker_id, blocked_id=user_id)
    db.session.add(block)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'User blocked'}), 200

@block_bp.route('/<int:user_id>', methods=['DELETE'])
@jwt_required()
def unblock_user(user_id):
    blocker_id = get_jwt_identity()
    
    block = BlockedUser.query.filter_by(blocker_id=blocker_id, blocked_id=user_id).first()
    if not block:
        return jsonify({'status': 'error', 'message': 'User not blocked'}), 404
    
    db.session.delete(block)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'User unblocked'}), 200
