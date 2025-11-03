from datetime import timedelta

from flask import Flask
from flask_jwt_extended import (
    JWTManager,
    create_access_token
)
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'

#--- JWT config ---
app.config['JWT_SECRET_KEY'] = "123456789098765" # put in EVN in production
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(minutes=30)
app.config['JWT_ACCESS_TOKEN_EXPIRE'] = timedelta(days=7)
jwt = JWTManager(app)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

from routes import *



if __name__ == '__main__':
    app.run()
