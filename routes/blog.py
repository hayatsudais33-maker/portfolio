from flask import Blueprint, render_template, abort, request
from models import BlogPost
from extensions import db

blog_bp = Blueprint('blog', __name__, url_prefix='/blog')

@blog_bp.route('/')
def list():
    category = request.args.get('category')
    q = request.args.get('q', '')
    page = request.args.get('page', 1, type=int)
    query = BlogPost.query.filter_by(published=True)
    if category:
        query = query.filter_by(category=category)
    if q:
        query = query.filter(BlogPost.title.contains(q))
    posts = query.order_by(BlogPost.created_at.desc()).paginate(page=page, per_page=6)
    return render_template('blog/list.html', posts=posts, category=category, q=q)

@blog_bp.route('/<slug>')
def detail(slug):
    post = BlogPost.query.filter_by(slug=slug, published=True).first_or_404()
    post.views += 1
    db.session.commit()
    related = BlogPost.query.filter(
        BlogPost.category == post.category,
        BlogPost.id != post.id,
        BlogPost.published == True
    ).limit(3).all()
    return render_template('blog/detail.html', post=post, related=related)
