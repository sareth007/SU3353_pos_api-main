from flask import jsonify
from app import app, db
from model.invoice import Invoice
from sqlalchemy import func
from datetime import datetime, timedelta

@app.get('/report/sales/daily')
def daily_sales():
    today = datetime.utcnow().date()
    total = db.session.query(func.sum(Invoice.total_amount)).filter(
        func.date(Invoice.created_at) == today
    ).scalar() or 0
    return {'date': str(today), 'total_sales': total}

@app.get('/report/sales/weekly')
def weekly_sales():
    start = datetime.utcnow().date() - timedelta(days=7)
    total = db.session.query(func.sum(Invoice.total_amount)).filter(
        Invoice.created_at >= start
    ).scalar() or 0
    return {'week_start': str(start), 'total_sales': total}

@app.get('/report/sales/monthly')
def monthly_sales():
    start = datetime.utcnow().replace(day=1)
    total = db.session.query(func.sum(Invoice.total_amount)).filter(
        Invoice.created_at >= start
    ).scalar() or 0
    return {'month_start': str(start.date()), 'total_sales': total}
