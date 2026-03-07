from app import create_app
from app.extensions import db
from app.models.user_model import User
from app.models.post_model import Post
from app.models.comment_model import Comment
from app.models.like_model import Like
from app.models.follow_model import Follow
from app.models.story_model import Story
from app.models.message_model import Message
from app.models.notification_model import Notification
from app.models.hashtag_model import Hashtag, PostHashtag
from app.utils.password_handler import hash_password
from datetime import datetime, timedelta

app = create_app()

with app.app_context():
    # Clear existing data
    db.drop_all()
    db.create_all()
    
    print("Creating dummy data...")
    
    # Create Users
    users = [
        User(username='john_doe', email='john@example.com', password_hash=hash_password('password123'), full_name='John Doe', bio='Travel enthusiast 🌍'),
        User(username='jane_smith', email='jane@example.com', password_hash=hash_password('password123'), full_name='Jane Smith', bio='Photographer 📸'),
        User(username='mike_wilson', email='mike@example.com', password_hash=hash_password('password123'), full_name='Mike Wilson', bio='Fitness coach 💪'),
        User(username='sarah_jones', email='sarah@example.com', password_hash=hash_password('password123'), full_name='Sarah Jones', bio='Food blogger 🍕'),
        User(username='alex_brown', email='alex@example.com', password_hash=hash_password('password123'), full_name='Alex Brown', bio='Tech geek 💻'),
    ]
    db.session.add_all(users)
    db.session.commit()
    print(f"✅ Created {len(users)} users")
    
    # Create Follows
    follows = [
        Follow(follower_id=1, following_id=2),
        Follow(follower_id=1, following_id=3),
        Follow(follower_id=2, following_id=1),
        Follow(follower_id=2, following_id=4),
        Follow(follower_id=3, following_id=1),
        Follow(follower_id=4, following_id=2),
        Follow(follower_id=5, following_id=1),
    ]
    db.session.add_all(follows)
    db.session.commit()
    print(f"✅ Created {len(follows)} follow relationships")
    
    # Create Posts
    posts = [
        Post(user_id=1, caption='Beautiful sunset at the beach 🌅 #sunset #beach', image_url='/uploads/posts/sunset.jpg'),
        Post(user_id=1, caption='Morning coffee ☕ #coffee #morning', image_url='/uploads/posts/coffee.jpg'),
        Post(user_id=2, caption='New camera gear! 📷 #photography #camera', image_url='/uploads/posts/camera.jpg'),
        Post(user_id=2, caption='Street photography session #streetphotography', image_url='/uploads/posts/street.jpg'),
        Post(user_id=3, caption='Leg day complete! 💪 #fitness #gym', image_url='/uploads/posts/gym.jpg'),
        Post(user_id=4, caption='Homemade pizza 🍕 #food #cooking', image_url='/uploads/posts/pizza.jpg'),
        Post(user_id=5, caption='New coding setup 💻 #coding #tech', image_url='/uploads/posts/setup.jpg'),
    ]
    db.session.add_all(posts)
    db.session.commit()
    print(f"✅ Created {len(posts)} posts")
    
    # Create Hashtags
    hashtags = [
        Hashtag(name='sunset', post_count=1),
        Hashtag(name='beach', post_count=1),
        Hashtag(name='coffee', post_count=1),
        Hashtag(name='photography', post_count=2),
        Hashtag(name='fitness', post_count=1),
        Hashtag(name='food', post_count=1),
        Hashtag(name='tech', post_count=1),
    ]
    db.session.add_all(hashtags)
    db.session.commit()
    print(f"✅ Created {len(hashtags)} hashtags")
    
    # Create Likes
    likes = [
        Like(post_id=1, user_id=2),
        Like(post_id=1, user_id=3),
        Like(post_id=1, user_id=4),
        Like(post_id=2, user_id=2),
        Like(post_id=3, user_id=1),
        Like(post_id=4, user_id=1),
        Like(post_id=5, user_id=1),
        Like(post_id=6, user_id=2),
    ]
    db.session.add_all(likes)
    db.session.commit()
    print(f"✅ Created {len(likes)} likes")
    
    # Create Comments
    comments = [
        Comment(post_id=1, user_id=2, content='Amazing shot! 😍'),
        Comment(post_id=1, user_id=3, content='Love the colors!'),
        Comment(post_id=2, user_id=2, content='Coffee time is the best time ☕'),
        Comment(post_id=3, user_id=1, content='Nice gear! What camera is that?'),
        Comment(post_id=5, user_id=1, content='Keep it up! 💪'),
        Comment(post_id=6, user_id=2, content='Looks delicious! 🍕'),
    ]
    db.session.add_all(comments)
    db.session.commit()
    print(f"✅ Created {len(comments)} comments")
    
    # Create Stories
    stories = [
        Story(user_id=1, image_url='/uploads/stories/story1.jpg'),
        Story(user_id=2, image_url='/uploads/stories/story2.jpg'),
        Story(user_id=3, image_url='/uploads/stories/story3.jpg'),
    ]
    db.session.add_all(stories)
    db.session.commit()
    print(f"✅ Created {len(stories)} stories")
    
    # Create Messages
    messages = [
        Message(sender_id=1, receiver_id=2, content='Hey! How are you?'),
        Message(sender_id=2, receiver_id=1, content='I\'m good! Thanks for asking 😊'),
        Message(sender_id=1, receiver_id=3, content='Great workout today!'),
        Message(sender_id=3, receiver_id=1, content='Yeah! Let\'s do it again tomorrow 💪'),
    ]
    db.session.add_all(messages)
    db.session.commit()
    print(f"✅ Created {len(messages)} messages")
    
    # Create Notifications
    notifications = [
        Notification(user_id=1, actor_id=2, type='like', post_id=1),
        Notification(user_id=1, actor_id=3, type='follow'),
        Notification(user_id=1, actor_id=2, type='comment', post_id=1),
        Notification(user_id=2, actor_id=1, type='like', post_id=3),
    ]
    db.session.add_all(notifications)
    db.session.commit()
    print(f"✅ Created {len(notifications)} notifications")
    
    print("\n" + "="*50)
    print("✅ DUMMY DATA CREATED SUCCESSFULLY!")
    print("="*50)
    print("\nTest Credentials:")
    print("  Username: john_doe | Password: password123")
    print("  Username: jane_smith | Password: password123")
    print("  Username: mike_wilson | Password: password123")
    print("  Username: sarah_jones | Password: password123")
    print("  Username: alex_brown | Password: password123")
    print("\nData Summary:")
    print(f"  - {len(users)} Users")
    print(f"  - {len(posts)} Posts")
    print(f"  - {len(likes)} Likes")
    print(f"  - {len(comments)} Comments")
    print(f"  - {len(follows)} Follows")
    print(f"  - {len(stories)} Stories")
    print(f"  - {len(messages)} Messages")
    print(f"  - {len(notifications)} Notifications")
    print(f"  - {len(hashtags)} Hashtags")
    print("\nYou can now test all APIs with real data!")
