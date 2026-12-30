    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone(timedelta(hours=5, minutes=30))))
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class FileOperation(db.Model):
    __tablename__ = "file_operations"
    id = db.Column(db.Integer, primary_key=True)
    original_filename = db.Column(db.String(255))
    encrypted_filename = db.Column(db.String(255))
    operation_type = db.Column(db.String(20))
    algorithm = db.Column(db.String(30), default="AES-256-GCM")
    file_size = db.Column(db.Integer)
    operation_status = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.now)
