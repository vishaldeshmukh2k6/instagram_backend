from app.extensions import db
from app.models.user_model import User
from app.utils.password_handler import hash_password, verify_password
from app.utils.jwt_handler import generate_tokens

def register_user(username, email, password, full_name=None):
    if User.query.filter_by(username=username).first():
        return None, 'Username already exists'
    if User.query.filter_by(email=email).first():
        return None, 'Email already exists'
    
    user = User(username=username, email=email, password_hash=hash_password(password), full_name=full_name)
    db.session.add(user)
    db.session.commit()
    return user, None

def login_user(username, password):
    user = User.query.filter_by(username=username).first()
    if not user or not verify_password(user.password_hash, password):
        return None, 'Invalid credentials'
    
    access_token, refresh_token = generate_tokens(user.id)
    return {'user': user, 'access_token': access_token, 'refresh_token': refresh_token}, None
