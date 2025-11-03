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
    data = request.get_json()
    if not data:
        return {'message': 'No product provided'}, 400

    if not data.get('name'):
        return {'message': 'name is required'}, 400
    if not data.get('category_id'):
        return {'message': 'category_id is required'}, 400
    if data.get('cost') is None:
        return {'message': 'cost is required'}, 400
    if data.get('price') is None:
        return {'message': 'price is required'}, 400
    if data.get('stock') is None:
        return {'message': 'stock is required'}, 400

    # Check category exists
    category = Category.query.get(data.get('category_id'))
    if not category:
        return {'message': 'Category not found'}, 404

    product_obj = Product(
        name=data.get('name'),
        category_id=data.get('category_id'),
        cost=data.get('cost'),
        price=data.get('price'),
        stock=data.get('stock')
    )
    db.session.add(product_obj)
    db.session.commit()

    last_id = product_obj.id
    last_product = get_product_detail(last_id)

    return {
        'message': 'Product created successfully',
        'product_id': product_obj.id,
        'product': last_product
    }, 201


@app.put('/product/update')
def update_product():
    data = request.get_json()
    if not data:
        return {'message': 'No product provided'}, 400
    if not data.get('id'):
        return {'message': 'id is required'}, 400
    if not data.get('name'):
        return {'message': 'name is required'}, 400
    if not data.get('category_id'):
        return {'message': 'category_id is required'}, 400
    if data.get('cost') is None:
        return {'message': 'cost is required'}, 400
    if data.get('price') is None:
        return {'message': 'price is required'}, 400
    if data.get('stock') is None:
        return {'message': 'stock is required'}, 400

    product_id = data.get('id')
    product_obj = Product.query.get(product_id)
    if not product_obj:
        return {'message': 'Product not found!'}, 404

    product_obj.name = data.get('name')
    product_obj.category_id = data.get('category_id')
    product_obj.cost = data.get('cost')
    product_obj.price = data.get('price')
    product_obj.stock = data.get('stock')
    db.session.commit()

    updated_product = get_product_detail(product_id)
    return {
        'status': 'Product updated successfully',
        'product': updated_product
    }, 200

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
