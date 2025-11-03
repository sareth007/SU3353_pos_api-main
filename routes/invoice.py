from flask import request, jsonify
from app import app, db
from model.invoice import Invoice

@app.get('/invoice')
def list_invoices():
    invoices = Invoice.query.all()
    return jsonify([
        {'id': i.id, 'customer_name': i.customer_name, 'total_amount': i.total_amount, 'created_at': i.created_at}
        for i in invoices
    ])

@app.post('/invoice')
def create_invoice():
    data = request.get_json()
    invoice = Invoice(
        customer_name=data.get('customer_name'),
        total_amount=data.get('total_amount', 0)
    )
    db.session.add(invoice)
    db.session.commit()
    return {'message': 'Invoice created', 'id': invoice.id}, 201
