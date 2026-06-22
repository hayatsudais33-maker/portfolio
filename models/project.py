from datetime import datetime
from extensions import db

class Project(db.Model):
    __tablename__ = 'projects'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    long_description = db.Column(db.Text)
    category = db.Column(db.String(100), nullable=False)
    technologies = db.Column(db.String(500))
    image_url = db.Column(db.String(500))
    live_url = db.Column(db.String(500))
    github_url = db.Column(db.String(500))
    featured = db.Column(db.Boolean, default=False)
    order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'long_description': self.long_description,
            'category': self.category,
            'technologies': self.technologies.split(',') if self.technologies else [],
            'image_url': self.image_url,
            'live_url': self.live_url,
            'github_url': self.github_url,
            'featured': self.featured,
            'created_at': self.created_at.strftime('%Y-%m-%d')
        }
