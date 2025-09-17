from flask import jsonify
from sqlalchemy import text
from app import app, db

@app.errorhandler(404)
def error_404(e):
    return jsonify({
        'message': 'Page not found'
    }), 404

@app.errorhandler(500)
def error_500(e):
    return jsonify({
        'message': 'Internal Server Error'
    }), 500