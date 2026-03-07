from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, create_access_token
from app.services.auth_service import register_user, login_user
from app.schemas.user_schema import user_schema

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    user, error = register_user(data.get('username'), data.get('email'), data.get('password'), data.get('full_name'))
    
    if error:
        return jsonify({'status': 'error', 'message': error}), 400
    
    return jsonify({'status': 'success', 'data': user_schema(user), 'message': 'User registered successfully'}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    result, error = login_user(data.get('username'), data.get('password'))
    
    if error:
        return jsonify({'status': 'error', 'message': error}), 401
    
    return jsonify({'status': 'success', 'data': {'user': user_schema(result['user']), 'access_token': result['access_token'], 'refresh_token': result['refresh_token']}, 'message': 'Login successful'}), 200

@auth_bp.route('/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh():
    user_id = str(get_jwt_identity())
    access_token = create_access_token(identity=user_id)
    return jsonify({'status': 'success', 'data': {'access_token': access_token}, 'message': 'Token refreshed'}), 200

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def get_current_user():
    from app.services.user_service import get_user_by_id
    user_id = int(get_jwt_identity())
    user = get_user_by_id(user_id)
    
    if not user:
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    
    return jsonify({'status': 'success', 'data': user_schema(user), 'message': 'User retrieved'}), 200
