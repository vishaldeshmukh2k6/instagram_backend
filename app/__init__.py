from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.extensions import db, migrate, jwt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    CORS(app)
    
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    
    from app.routes.auth_routes import auth_bp
    from app.routes.user_routes import user_bp
    from app.routes.post_routes import post_bp
    from app.routes.comment_routes import comment_bp
    from app.routes.like_routes import like_bp
    from app.routes.follow_routes import follow_bp
    from app.routes.story_routes import story_bp
    from app.routes.notification_routes import notification_bp
    from app.routes.chat_routes import chat_bp
    from app.routes.saved_routes import saved_bp
    from app.routes.reel_routes import reel_bp
    from app.routes.highlight_routes import highlight_bp
    from app.routes.search_routes import search_bp
    from app.routes.hashtag_routes import hashtag_bp
    from app.routes.story_view_routes import story_view_bp
    from app.routes.block_routes import block_bp
    from app.routes.archive_routes import archive_bp
    from app.routes.close_friend_routes import close_friend_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(post_bp)
    app.register_blueprint(comment_bp)
    app.register_blueprint(like_bp)
    app.register_blueprint(follow_bp)
    app.register_blueprint(story_bp)
    app.register_blueprint(notification_bp)
    app.register_blueprint(chat_bp)
    app.register_blueprint(saved_bp)
    app.register_blueprint(reel_bp)
    app.register_blueprint(highlight_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(hashtag_bp)
    app.register_blueprint(story_view_bp)
    app.register_blueprint(block_bp)
    app.register_blueprint(archive_bp)
    app.register_blueprint(close_friend_bp)
    
    return app
