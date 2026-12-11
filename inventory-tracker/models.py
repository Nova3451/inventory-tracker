from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class Asset(db.Model):
    __tablename__ = "assets"

    asset_id = db.Column(db.Integer, primary_key=True)
    asset_name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    serial_number = db.Column(db.String(100), unique=True)
    assigned_user = db.Column(db.String(100))
    location = db.Column(db.String(100))

    status = db.Column(
        db.String(20),
        nullable=False,
        default="Available"
    )

    purchase_date = db.Column(db.Date)
    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<Asset {self.asset_name}>"