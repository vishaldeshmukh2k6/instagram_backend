from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.reel_model import Reel, ReelLike, ReelComment
from app.utils.file_upload import save_file

reel_bp = Blueprint('reel', __name__, url_prefix='/api/reels')

@reel_bp.route('', methods=['POST'])
@jwt_required()
def create_reel():
    user_id = int(get_jwt_identity())
    
    if 'video' not in request.files:
        return jsonify({'status': 'error', 'message': 'No video provided'}), 400
    
    video = request.files['video']
    video_filename = save_file(video, 'uploads/reels')
    
    if not video_filename:
        return jsonify({'status': 'error', 'message': 'Invalid file'}), 400
    
    reel = Reel(
        user_id=user_id,
        video_url=f'/uploads/reels/{video_filename}',
        caption=request.form.get('caption'),
        audio_name=request.form.get('audio_name')
    )
    db.session.add(reel)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {'id': reel.id}, 'message': 'Reel created'}), 201

@reel_bp.route('/<int:reel_id>', methods=['GET'])
@jwt_required()
def get_reel(reel_id):
    reel = Reel.query.get(reel_id)
    if not reel:
        return jsonify({'status': 'error', 'message': 'Reel not found'}), 404
    
    reel.views_count += 1
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {
        'id': reel.id,
        'video_url': reel.video_url,
        'caption': reel.caption,
        'views_count': reel.views_count,
        'likes_count': reel.likes.count()
    }, 'message': 'Reel retrieved'}), 200

@reel_bp.route('/feed', methods=['GET'])
@jwt_required()
def get_reels_feed():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    reels = Reel.query.order_by(Reel.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({'status': 'success', 'data': {
        'reels': [{'id': r.id, 'video_url': r.video_url, 'caption': r.caption} for r in reels.items],
        'total': reels.total
    }, 'message': 'Reels retrieved'}), 200

@reel_bp.route('/<int:reel_id>/like', methods=['POST'])
@jwt_required()
def like_reel(reel_id):
    user_id = int(get_jwt_identity())
    
    existing = ReelLike.query.filter_by(reel_id=reel_id, user_id=user_id).first()
    if existing:
        return jsonify({'status': 'error', 'message': 'Already liked'}), 400
    
    like = ReelLike(reel_id=reel_id, user_id=user_id)
    db.session.add(like)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Reel liked'}), 200

@reel_bp.route('/<int:reel_id>/comment', methods=['POST'])
@jwt_required()
def comment_on_reel(reel_id):
    user_id = int(get_jwt_identity())
    data = request.get_json()
    
    comment = ReelComment(reel_id=reel_id, user_id=user_id, content=data.get('content'))
    db.session.add(comment)
    db.session.commit()
    
    return jsonify({'status': 'success', 'data': {}, 'message': 'Comment added'}), 201
