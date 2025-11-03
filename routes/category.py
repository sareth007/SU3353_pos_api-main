from flask import request, jsonify
from app import app, db
from model.category import Category

@app.get('/category')
def list_categories():
    categories = Category.query.all()
    return jsonify([{'id': c.id, 'name': c.name} for c in categories])

@app.post('/category')
def create_category():
    data = request.get_json()
    name = data.get('name')
    if not name:
        return {'error': 'Name is required'}, 400
    cat = Category(name=name)
    db.session.add(cat)
    db.session.commit()
    return {'message': 'Category created', 'id': cat.id}, 201

@app.put('/category/<int:id>')
def update_category(id):
    cat = Category.query.get(id)
    if not cat:
        return {'error': 'Category not found'}, 404
    data = request.get_json()
    cat.name = data.get('name', cat.name)
    db.session.commit()
    return {'message': 'Category updated'}

@app.delete('/category/<int:id>')
def delete_category(id):
    cat = Category.query.get(id)
    if not cat:
        return {'error': 'Category not found'}, 404
    db.session.delete(cat)
    db.session.commit()
    return {'message': 'Category deleted'}
