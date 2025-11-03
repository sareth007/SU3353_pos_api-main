from flask import request, jsonify
from app import app, db
from model.invoice_detail import InvoiceDetail

@app.post('/invoice_detail')
def create_detail():
    data = request.get_json()
    detail = InvoiceDetail(
        invoice_id=data.get('invoice_id'),
        product_id=data.get('product_id'),
        quantity=data.get('quantity'),
        price=data.get('price')
    )
    db.session.add(detail)
    db.session.commit()
    return {'message': 'Invoice detail added', 'id': detail.id}, 201

@app.put('/invoice_detail/<int:id>')
def update_detail(id):
    detail = InvoiceDetail.query.get(id)
    if not detail:
        return {'error': 'Detail not found'}, 404
    data = request.get_json()
    detail.quantity = data.get('quantity', detail.quantity)
    detail.price = data.get('price', detail.price)
    db.session.commit()
    return {'message': 'Detail updated'}

@app.delete('/invoice_detail/<int:id>')
def delete_detail(id):
    detail = InvoiceDetail.query.get(id)
    if not detail:
        return {'error': 'Detail not found'}, 404
    db.session.delete(detail)
    db.session.commit()
    return {'message': 'Detail deleted'}
