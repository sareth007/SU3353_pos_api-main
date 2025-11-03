from flask import jsonify, request
from model.user import User
from app import app, db
from werkzeug.security import generate_password_hash, check_password_hash


@app.route('/user/list')
def get_all_user():
    users = User.query.all()
    if not users:
        return jsonify({'message': 'No users found'}), 404
    rows = []
    for user in users:
        rows.append({
            'id': user.id,
            'Name': user.name.upper() if user.name else None,
            'active': True,
            'profile': user.profile
        })
    return jsonify(rows), 200

@app.route('/user/list/<int:user_id>')
def get_user_by_id(user_id):
    return get_all_by_id(user_id)

@app.post('/user/create')
def create_user():
    data = request.get_json()
    if not data:
        return {'message': 'No user user provide'}
    if not data.get('name'):
        return {'message': 'name required'}
    if not data.get('password'):
        return {'message': 'password required'}
    if not data.get('profile'):
        return {'message': 'profile required'}

    name = data.get('name')
    password = data.get('password')
    profile = data.get('profile')

    user_obj = User(
        name=name,
        password=generate_password_hash(password),
        profile=profile)
    db.session.add(user_obj)
    db.session.commit()

    last_id = user_obj.id
    last_user = get_all_by_id(last_id)

    return {
        'message': 'User created successfully',
        'user_id': user_obj.id,
        'user': last_user
    }, 201

@app.put('/user/update')
def update_user():
    user = request.get_json()
    if not user:
        return {'message': 'No user provided'}, 400
    if not user.get('id'):
        return {'message': 'id is required'}, 400
    if not user.get('name'):
        return {'message': 'name is required'}, 400
    if not user.get('profile'):
        return {'message': 'profile is required'}, 400

    user_id = user.get('id')

    user_obj = User.query.get(user_id)
    if not user_obj:
        return {'message': 'user not found!'}, 404

    user_obj.name = user.get('name')
    user_obj.profile = user.get('profile')
    db.session.commit()

    updated_user = get_all_by_id(user_id)
    return {
        'status': 'User updated successfully',
        'user': updated_user
    }, 200

@app.delete('/user/delete')
def delete_user():
    data = request.get_json()
    if not data.get('user_id'):
        return {'error': 'user_id is required'}, 400

    user_id = data.get('user_id')

    user_obj = User.query.get(user_id)
    if not user_obj:
        return {'error': 'user not found!'}, 404

    db.session.delete(user_obj)
    db.session.commit()

    return {
        'status': 'success',
        'message': f'User with id {user_id} deleted successfully'
    }, 200

# def get_all_user():
#     users = User.query.all()
#     if not users:
#         return jsonify({'message': 'No users found'}), 404
#     rows = []
#     for user in users:
#         rows.append({
#             'id': user.id,
#             'Name': user.name.upper() if user.name else None,
#             'active': True,
#             'profile': user.profile
#         })
#     return jsonify(rows), 200

def get_all_by_id(user_id):
    user = User.query.get(user_id)
    if not user:
        return {'error': 'User not found'}
    return {
        'id': user.id,
        'name': user.name,
        'password': user.password,
        'profile': user.profile
    }
