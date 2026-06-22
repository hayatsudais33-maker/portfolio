from flask import Blueprint, jsonify, request
from models import Project, BlogPost, Testimonial

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/projects')
def projects():
    category = request.args.get('category')
    q = request.args.get('q', '')
    query = Project.query
    if category and category != 'all':
        query = query.filter_by(category=category)
    if q:
        query = query.filter(Project.title.contains(q))
    projects = query.order_by(Project.order).all()
    return jsonify([p.to_dict() for p in projects])

@api_bp.route('/blog')
def blog():
    posts = BlogPost.query.filter_by(published=True).order_by(BlogPost.created_at.desc()).limit(6).all()
    return jsonify([p.to_dict() for p in posts])

@api_bp.route('/testimonials')
def testimonials():
    ts = Testimonial.query.filter_by(featured=True).all()
    return jsonify([{
        'id': t.id, 'name': t.name, 'role': t.role,
        'company': t.company, 'content': t.content,
        'rating': t.rating, 'avatar_url': t.avatar_url
    } for t in ts])
