from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from models import Project, BlogPost, Testimonial, Contact
from forms import ProjectForm, BlogPostForm, TestimonialForm
from extensions import db
from utils import slugify

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated

@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    stats = {
        'projects': Project.query.count(),
        'posts': BlogPost.query.count(),
        'testimonials': Testimonial.query.count(),
        'contacts': Contact.query.count(),
        'unread_contacts': Contact.query.filter_by(read=False).count(),
    }
    recent_contacts = Contact.query.order_by(Contact.created_at.desc()).limit(5).all()
    return render_template('admin/dashboard.html', stats=stats, recent_contacts=recent_contacts)

# ──── PROJECTS ────
@admin_bp.route('/projects')
@login_required
@admin_required
def projects():
    projects = Project.query.order_by(Project.order).all()
    return render_template('admin/projects.html', projects=projects)

@admin_bp.route('/projects/new', methods=['GET', 'POST'])
@login_required
@admin_required
def new_project():
    form = ProjectForm()
    if form.validate_on_submit():
        project = Project(
            title=form.title.data,
            description=form.description.data,
            long_description=form.long_description.data,
            category=form.category.data,
            technologies=form.technologies.data,
            image_url=form.image_url.data,
            live_url=form.live_url.data,
            github_url=form.github_url.data,
            featured=form.featured.data,
            order=form.order.data
        )
        db.session.add(project)
        db.session.commit()
        flash('Project created successfully!', 'success')
        return redirect(url_for('admin.projects'))
    return render_template('admin/project_form.html', form=form, title='New Project')

@admin_bp.route('/projects/<int:id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_project(id):
    project = Project.query.get_or_404(id)
    form = ProjectForm(obj=project)
    if form.validate_on_submit():
        form.populate_obj(project)
        db.session.commit()
        flash('Project updated!', 'success')
        return redirect(url_for('admin.projects'))
    return render_template('admin/project_form.html', form=form, title='Edit Project')

@admin_bp.route('/projects/<int:id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_project(id):
    project = Project.query.get_or_404(id)
    db.session.delete(project)
    db.session.commit()
    return jsonify({'success': True})

# ──── BLOG ────
@admin_bp.route('/blog')
@login_required
@admin_required
def blog():
    posts = BlogPost.query.order_by(BlogPost.created_at.desc()).all()
    return render_template('admin/blog.html', posts=posts)

@admin_bp.route('/blog/new', methods=['GET', 'POST'])
@login_required
@admin_required
def new_post():
    form = BlogPostForm()
    if form.validate_on_submit():
        slug = slugify(form.title.data)
        existing = BlogPost.query.filter_by(slug=slug).first()
        if existing:
            slug = f"{slug}-{BlogPost.query.count() + 1}"
        post = BlogPost(
            title=form.title.data,
            slug=slug,
            excerpt=form.excerpt.data,
            content=form.content.data,
            category=form.category.data,
            tags=form.tags.data,
            image_url=form.image_url.data,
            published=form.published.data,
            read_time=form.read_time.data
        )
        db.session.add(post)
        db.session.commit()
        flash('Post created!', 'success')
        return redirect(url_for('admin.blog'))
    return render_template('admin/post_form.html', form=form, title='New Post')

@admin_bp.route('/blog/<int:id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_post(id):
    post = BlogPost.query.get_or_404(id)
    form = BlogPostForm(obj=post)
    if form.validate_on_submit():
        form.populate_obj(post)
        db.session.commit()
        flash('Post updated!', 'success')
        return redirect(url_for('admin.blog'))
    return render_template('admin/post_form.html', form=form, title='Edit Post')

@admin_bp.route('/blog/<int:id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_post(id):
    post = BlogPost.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()
    return jsonify({'success': True})

# ──── TESTIMONIALS ────
@admin_bp.route('/testimonials')
@login_required
@admin_required
def testimonials():
    testimonials = Testimonial.query.order_by(Testimonial.created_at.desc()).all()
    return render_template('admin/testimonials.html', testimonials=testimonials)

@admin_bp.route('/testimonials/new', methods=['GET', 'POST'])
@login_required
@admin_required
def new_testimonial():
    form = TestimonialForm()
    if form.validate_on_submit():
        t = Testimonial(
            name=form.name.data, role=form.role.data, company=form.company.data,
            content=form.content.data, rating=form.rating.data,
            avatar_url=form.avatar_url.data, featured=form.featured.data
        )
        db.session.add(t)
        db.session.commit()
        flash('Testimonial added!', 'success')
        return redirect(url_for('admin.testimonials'))
    return render_template('admin/testimonial_form.html', form=form, title='New Testimonial')

@admin_bp.route('/testimonials/<int:id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_testimonial(id):
    t = Testimonial.query.get_or_404(id)
    form = TestimonialForm(obj=t)
    if form.validate_on_submit():
        form.populate_obj(t)
        db.session.commit()
        flash('Testimonial updated!', 'success')
        return redirect(url_for('admin.testimonials'))
    return render_template('admin/testimonial_form.html', form=form, title='Edit Testimonial')

@admin_bp.route('/testimonials/<int:id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_testimonial(id):
    t = Testimonial.query.get_or_404(id)
    db.session.delete(t)
    db.session.commit()
    return jsonify({'success': True})

# ──── CONTACTS ────
@admin_bp.route('/contacts')
@login_required
@admin_required
def contacts():
    contacts = Contact.query.order_by(Contact.created_at.desc()).all()
    return render_template('admin/contacts.html', contacts=contacts)

@admin_bp.route('/contacts/<int:id>/read', methods=['POST'])
@login_required
@admin_required
def mark_read(id):
    contact = Contact.query.get_or_404(id)
    contact.read = True
    db.session.commit()
    return jsonify({'success': True})

@admin_bp.route('/contacts/<int:id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_contact(id):
    contact = Contact.query.get_or_404(id)
    db.session.delete(contact)
    db.session.commit()
    return jsonify({'success': True})
