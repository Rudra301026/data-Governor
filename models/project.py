from datetime import datetime
from models.base import db

class Project(db.Model):
    __tablename__ = 'projects'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    records = db.relationship('ProjectRecord', backref='project', lazy=True, cascade="all, delete-orphan")

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'created_at': self.created_at.isoformat(),
            'data': [r.to_dict() for r in self.records]
        }

class ProjectRecord(db.Model):
    __tablename__ = 'project_records'

    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey('projects.id'), nullable=False)
    
    vendor = db.Column(db.String(200))
    item = db.Column(db.Text)
    price = db.Column(db.Float)
    date = db.Column(db.String(50)) # Keeping as string for simplicity with Excel import, or convert to Date
    po_number = db.Column(db.String(100))
    project_name = db.Column(db.String(200))

    def to_dict(self):
        return {
            'id': self.id,
            'vendor': self.vendor,
            'item': self.item,
            'price': self.price,
            'date': self.date,
            'poNumber': self.po_number,
            'project': self.project_name
        }
