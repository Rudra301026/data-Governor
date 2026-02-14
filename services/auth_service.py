from models.user import User
from models.base import db
from utils.password_helper import hash_password, check_password
from utils.jwt_helper import generate_token

class AuthService:
    @staticmethod
    def login(email, password):
        user = User.query.filter_by(email=email).first()
        if user and check_password(password, user.password_hash):
            return {
                'success': True,
                'token': generate_token(user.id),
                'user': user.to_dict()
            }
        return {'success': False, 'message': 'Invalid credentials'}

    @staticmethod
    def signup(data):
        email = data.get('email')
        if not email.endswith('@adventz.com'):
            return {'success': False, 'message': 'Email must be from @adventz.com'}
        
        if User.query.filter_by(email=email).first():
            return {'success': False, 'message': 'User already exists'}

        new_user = User(
            email=email,
            password_hash=hash_password(data.get('password')),
            name=data.get('name'),
            phone=data.get('phone')
        )
        db.session.add(new_user)
        db.session.commit()
        
        return {'success': True, 'message': 'User created successfully'}
