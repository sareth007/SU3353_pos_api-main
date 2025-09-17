from flask import jsonify
from sqlalchemy import text
from app import app, db   # import the app and db from app.py

@app.route('/user/list')
def get_user():
    sql = text(""" SELECT id, 
               upper(name) AS Name, 
               'true' AS active, 
               profile 
        FROM user
        """)
    result = db.session.execute(sql).fetchall()
    rows = [dict(row._mapping) for row in result]
    return jsonify(rows)
@app.route('/user/list/<int:user_id>')
def get_user_by_id(user_id):
    sql = text("""
        SELECT id, 
               upper(name) AS Name, 
               'true' AS active, 
               profile 
        FROM user
        WHERE id = :user_id
    """)
    result = db.session.execute(sql, {"user_id": user_id}).fetchone()
    row = dict(result._mapping)  # will throw an error if result is None
    return jsonify(row)
