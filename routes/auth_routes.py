from flask import Blueprint, request, jsonify
from services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        result = AuthService.login(data.get('email'), data.get('password'))
        if result['success']:
            return jsonify(result), 200
        return jsonify(result), 401
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@auth_bp.route('/signup', methods=['POST'])
def signup():
    try:
        data = request.get_json()
        result = AuthService.signup(data)
        if result['success']:
            return jsonify(result), 201
        return jsonify(result), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@auth_bp.route('/forgot-password', methods=['POST'])
def forgot_password():
    # Mock implementation as per existing flow
    return jsonify({'success': True, 'message': 'OTP sent'}), 200
