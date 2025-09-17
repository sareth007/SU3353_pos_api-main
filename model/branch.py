from app import db

class Branch(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    logo = db.Column(db.String(256))
    phone = db.Column(db.String(32))
    address = db.Column(db.String(256))