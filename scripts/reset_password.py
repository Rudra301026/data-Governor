import sys
import os

# Add parent directory to path to import app and models
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from models.user import User
from models.base import db
from utils.password_helper import hash_password

app = create_app()

def list_users():
    with app.app_context():
        users = User.query.all()
        print(f"{'ID':<5} {'Email':<30} {'Name':<20}")
        print("-" * 60)
        for user in users:
            print(f"{user.id:<5} {user.email:<30} {user.name:<20}")

def reset_password(email, new_password):
    with app.app_context():
        user = User.query.filter_by(email=email).first()
        if not user:
            print(f"Error: User with email '{email}' not found.")
            return
        
        user.password_hash = hash_password(new_password)
        db.session.commit()
        print(f"Success: Password for '{email}' has been reset.")

if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--list":
        list_users()
    elif len(sys.argv) == 3:
        email = sys.argv[1]
        password = sys.argv[2]
        reset_password(email, password)
    else:
        print("Usage:")
        print("  List users:   python scripts/reset_password.py --list")
        print("  Reset pwd:    python scripts/reset_password.py <email> <new_password>")
