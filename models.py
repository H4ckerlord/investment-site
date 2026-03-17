from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    legal_names = db.Column(db.String(100), nullable=False)
    dob = db.Column(db.Date, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    country = db.Column(db.String(50), nullable=False)
    employment_status = db.Column(db.String(20), nullable=False)
    invested_before = db.Column(db.String(10), nullable=False)
    photo = db.Column(db.String(200), nullable=False)
    source_income = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(8), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)
    approved = db.Column(db.Boolean, default=False)
    wallet_imported = db.Column(db.Boolean, default=False)
    funded = db.Column(db.Boolean, default=False)
    btc_balance = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<User {self.username}>'