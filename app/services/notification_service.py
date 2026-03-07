from app.extensions import db
from app.models.notification_model import Notification

def create_notification(user_id, actor_id, notification_type, post_id=None):
    if user_id == actor_id:
        return None
    
    notification = Notification(user_id=user_id, actor_id=actor_id, type=notification_type, post_id=post_id)
    db.session.add(notification)
    db.session.commit()
    return notification

def get_user_notifications(user_id):
    return Notification.query.filter_by(user_id=user_id).order_by(Notification.created_at.desc()).all()

def mark_notification_read(notification_id, user_id):
    notification = Notification.query.get(notification_id)
    if not notification or notification.user_id != user_id:
        return False
    
    notification.is_read = True
    db.session.commit()
    return True

def mark_all_notifications_read(user_id):
    Notification.query.filter_by(user_id=user_id, is_read=False).update({'is_read': True})
    db.session.commit()
    return True
