from flask import jsonify, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity,get_jwt

from model.user import User
from app import app, db
from werkzeug.security import generate_password_hash, check_password_hash


@app.post('/login')
def login(USERS=None):
    data = request.get_json()
    username =(data.get("username") or "").strip()
    password =data.get("password") or ""

    user = User.query.filter_by(name=username).first()
    if not user:
        return jsonify({'message': 'Bad username or password'}), 401
    else:
        if check_password_hash(user.password, password):
            access = create_access_token(
                identity=str(user.id),
                additional_claims={
                    'user_id': str(user.id),
                    'name': str(user.name),
                    'profile': str(user.profile),
                })
            return jsonify({'access_token': access})
        else:
            return jsonify({'message': 'Bad username or password'}), 401

@app.get('/me')
@jwt_required()
def me():
    user_id = get_jwt_identity()
    claims = get_jwt()
    return jsonify({
        'user_id': user_id,
        'name': claims.get('name'),
        'profile': claims.get('profile'),
    }), 200