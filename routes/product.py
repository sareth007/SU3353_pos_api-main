from decimal import Decimal

from flask import jsonify, request
from app import app, db
from model.product import Product
from model.category import Category

@app.get('/product')
def list_products():
    products = Product.query.all()
    result = []
    for p in products:
        result.append({
            'id': p.id,
            'name': p.name,
            'category_id': p.category_id,
            'cost': float(p.cost),
            'price': float(p.price),
            'stock': p.stock
        })
    return jsonify(result), 200

@app.get('/product/<int:id>')
def get_product(id):
    product = Product.query.get(id)
    if not product:
        return jsonify({'message': 'Product not found'}), 404

    return jsonify({
        'id': product.id,
        'name': product.name,
        'category_id': product.category_id,
        'cost': float(product.cost),
        'price': float(product.price),
        'stock': product.stock
    }), 200

@app.post('/product/create')
def create_product():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'message': 'No product provided'}), 400

        # Required field checks
        required_fields = ['name', 'category_id', 'cost', 'price', 'stock']
        for field in required_fields:
            if data.get(field) is None:
                return jsonify({'message': f'{field} is required'}), 400

        # Check category exists
        category = Category.query.get(data['category_id'])
        if not category:
            return jsonify({'message': 'Category not found'}), 404

        # Create new product
        product_obj = Product(
            name=data['name'],
            category_id=data['category_id'],
            cost=Decimal(str(data['cost'])),
            price=Decimal(str(data['price'])),
            stock=data['stock']
        )

        db.session.add(product_obj)
        db.session.commit()

        return jsonify({
            'message': 'Product created successfully',
            'product_id': product_obj.id
        }), 201

    except Exception as e:
        db.session.rollback()
        # Show the real error message to help you debug
        return jsonify({'error': str(e)}), 500


@app.put('/product/update')
def update_product():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'message': 'No product provided'}), 400

        required_fields = ['id', 'name', 'category_id', 'cost', 'price', 'stock']
        for field in required_fields:
            if data.get(field) is None:
                return jsonify({'message': f'{field} is required'}), 400

        # Find the product
        product = Product.query.get(data['id'])
        if not product:
            return jsonify({'message': 'Product not found'}), 404

        # Check category exists
        category = Category.query.get(data['category_id'])
        if not category:
            return jsonify({'message': 'Category not found'}), 404

        # Update product fields
        product.name = data['name']
        product.category_id = data['category_id']
        product.cost = Decimal(str(data['cost']))
        product.price = Decimal(str(data['price']))
        product.stock = data['stock']

        db.session.commit()

        return jsonify({
            'message': 'Product updated successfully',
            'product': {
                'id': product.id,
                'name': product.name,
                'category_id': product.category_id,
                'category_name': product.category.name,
                'cost': float(product.cost),
                'price': float(product.price),
                'stock': product.stock
            }
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@app.delete('/product/delete')
def delete_product():
    data = request.get_json()
    if not data or not data.get('product_id'):
        return {'error': 'product_id is required'}, 400

    product_id = data.get('product_id')
    product_obj = Product.query.get(product_id)
    if not product_obj:
        return {'error': 'Product not found!'}, 404

    db.session.delete(product_obj)
    db.session.commit()

    return {
        'status': 'success',
        'message': f'Product with id {product_id} deleted successfully'
    }, 200

def get_product_detail(product_id):
    product = Product.query.get(product_id)
    if not product:
        return {'error': 'Product not found'}

    return {
        'id': product.id,
        'name': product.name,
        'category_id': product.category_id,
        'category_name': product.category.name if product.category else None,
        'cost': float(product.cost or 0),
        'price': float(product.price or 0),
        'stock': product.stock
    }