from flask import Blueprint, render_template, request, jsonify, redirect, url_for
from models import Project, BlogPost, Testimonial, Contact
from extensions import db
from utils import send_contact_email

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    projects = Project.query.filter_by(featured=True).order_by(Project.order).limit(6).all()
    testimonials = Testimonial.query.filter_by(featured=True).limit(6).all()
    posts = BlogPost.query.filter_by(published=True).order_by(BlogPost.created_at.desc()).limit(3).all()
    return render_template('index.html', projects=projects, testimonials=testimonials, posts=posts)

@main_bp.route('/contact', methods=['POST'])
def contact():
    name    = request.form.get('name', '').strip()
    email   = request.form.get('email', '').strip()
    service = request.form.get('service', '').strip()
    budget  = request.form.get('budget', '').strip()
    message = request.form.get('message', '').strip()

    if not name or not email or not message:
        return jsonify({'success': False, 'message': 'Name, email and message are required.'}), 400

    if '@' not in email:
        return jsonify({'success': False, 'message': 'Please enter a valid email address.'}), 400

    new_contact = Contact(
        name=name, email=email,
        service=service, budget=budget, message=message
    )
    db.session.add(new_contact)
    db.session.commit()

    try:
        send_contact_email(new_contact)
    except Exception:
        pass  # don't fail if email sending fails

    return jsonify({
        'success': True,
        'message': "Message received! I'll get back to you within 24 hours."
    })

@main_bp.route('/sitemap.xml')
def sitemap():
    from flask import Response
    pages = [
        {'loc': url_for('main.index', _external=True), 'priority': '1.0'},
        {'loc': url_for('blog.list', _external=True), 'priority': '0.8'},
    ]
    for post in BlogPost.query.filter_by(published=True).all():
        pages.append({'loc': url_for('blog.detail', slug=post.slug, _external=True), 'priority': '0.6'})
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for p in pages:
        xml += f'  <url><loc>{p["loc"]}</loc><priority>{p["priority"]}</priority></url>\n'
    xml += '</urlset>'
    return Response(xml, mimetype='application/xml')

@main_bp.route('/robots.txt')
def robots():
    from flask import Response
    txt = "User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: " + url_for('main.sitemap', _external=True)
    return Response(txt, mimetype='text/plain')
