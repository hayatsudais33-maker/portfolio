import os
from flask import Flask
from config import config
from extensions import db, login_manager, mail, csrf, migrate

def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'default')

    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Init extensions
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    csrf.init_app(app)
    migrate.init_app(app, db)

    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'warning'

    @login_manager.user_loader
    def load_user(user_id):
        from models.user import User
        return User.query.get(int(user_id))

    # Register blueprints
    from routes import main_bp, auth_bp, admin_bp, blog_bp, api_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(blog_bp)
    app.register_blueprint(api_bp)

    # Exempt API from CSRF
    csrf.exempt(api_bp)
    csrf.exempt(main_bp)

    # Create tables and seed data
    with app.app_context():
        db.create_all()
        _seed_data(app)

    return app

def _seed_data(app):
    from models.user import User
    from models.project import Project
    from models.testimonial import Testimonial
    from models.blog import BlogPost
    from utils.helpers import slugify

    # Create admin user
    if not User.query.filter_by(username=app.config['ADMIN_USERNAME']).first():
        admin = User(
            username=app.config['ADMIN_USERNAME'],
            email=app.config['ADMIN_EMAIL'],
            is_admin=True
        )
        admin.set_password(app.config['ADMIN_PASSWORD'])
        db.session.add(admin)

    # Seed projects
    if Project.query.count() == 0:
        projects = [
            Project(title='NeuroTrade AI', description='ML-powered algorithmic trading platform with real-time market analysis, predictive models, and automated execution.', long_description='Built with Python, TensorFlow, and Flask. Integrates with multiple broker APIs. Processes 50k+ data points per second for pattern recognition and trade signal generation.', category='machine-learning', technologies='Python,TensorFlow,Flask,PostgreSQL,Redis,Docker', image_url='https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?w=800&auto=format&fit=crop', live_url='#', github_url='#', featured=True, order=1),
            Project(title='CloudSync Dashboard', description='Enterprise SaaS dashboard for multi-cloud resource management with real-time analytics and cost optimization.', long_description='Full-stack web application with React frontend and Flask API backend. Manages AWS, GCP, and Azure resources from a single pane of glass.', category='web-development', technologies='Flask,React,PostgreSQL,AWS,Docker,Kubernetes', image_url='https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=800&auto=format&fit=crop', live_url='#', github_url='#', featured=True, order=2),
            Project(title='ContentAI Writer', description='GPT-4 powered content generation platform with SEO analysis, keyword tracking, and multi-language support.', long_description='Automated content pipeline that generates, optimizes, and publishes SEO-ready articles. Integrates with WordPress, Shopify, and custom CMS platforms.', category='automation', technologies='Python,OpenAI API,Flask,Celery,Redis,PostgreSQL', image_url='https://images.unsplash.com/photo-1455390582262-044cdead277a?w=800&auto=format&fit=crop', live_url='#', github_url='#', featured=True, order=3),
            Project(title='DataPulse API', description='High-performance REST API serving 10M+ requests/day with real-time WebSocket streams and intelligent caching.', long_description='Microservices architecture with auto-scaling, rate limiting, and comprehensive API documentation. Built for sub-10ms response times.', category='api', technologies='Flask,FastAPI,Redis,PostgreSQL,Nginx,Docker', image_url='https://images.unsplash.com/photo-1558494949-ef010cbdcc31?w=800&auto=format&fit=crop', live_url='#', github_url='#', featured=True, order=4),
            Project(title='EduFlow LMS', description='Complete learning management system for 10,000+ students with video streaming, quizzes, and progress analytics.', long_description='Multi-tenant SaaS platform with custom branding, payment processing, and certificate generation. Mobile-responsive with offline support.', category='web-development', technologies='Flask,PostgreSQL,Redis,FFmpeg,Stripe,AWS S3', image_url='https://images.unsplash.com/photo-1501504905252-473c47e087f8?w=800&auto=format&fit=crop', live_url='#', github_url='#', featured=True, order=5),
            Project(title='AutoSEO Suite', description='Automated SEO auditing, competitor analysis, and content optimization platform for digital marketing agencies.', long_description='Crawls thousands of pages, generates actionable reports, and provides AI-driven recommendations. Integrates with Google Search Console and Analytics.', category='automation', technologies='Python,Scrapy,Flask,PostgreSQL,Celery,Chart.js', image_url='https://images.unsplash.com/photo-1432888498266-38ffec3eaf0a?w=800&auto=format&fit=crop', live_url='#', github_url='#', featured=True, order=6),
        ]
        db.session.add_all(projects)

    # Seed testimonials
    if Testimonial.query.count() == 0:
        testimonials = [
            Testimonial(name='James Carter', role='CTO', company='TechVentures Inc.', content='Sudais delivered an exceptional ML pipeline that increased our prediction accuracy by 40%. His deep understanding of both the technical and business requirements made him stand out from every other developer we\'ve worked with.', rating=5, avatar_url='https://i.pravatar.cc/150?img=11', featured=True),
            Testimonial(name='Sarah Mitchell', role='Founder & CEO', company='GrowthLab Agency', content='The custom automation system Sudais built saved our team 30+ hours per week. The code is clean, well-documented, and the support throughout the project was outstanding. Highly recommend for any complex technical projects.', rating=5, avatar_url='https://i.pravatar.cc/150?img=5', featured=True),
            Testimonial(name='Ahmed Al-Rashid', role='Product Manager', company='FinTech Solutions', content='We needed a high-performance API that could handle millions of requests. Sudais delivered beyond expectations — the system has maintained 99.9% uptime and the response times are incredible. Professional and reliable.', rating=5, avatar_url='https://i.pravatar.cc/150?img=13', featured=True),
            Testimonial(name='Emily Chen', role='Marketing Director', company='ContentFirst Co.', content='The SEO content Sudais produced ranked our articles on page 1 within weeks. His combination of technical knowledge and writing ability is rare. The ROI on this engagement was 5x within three months.', rating=5, avatar_url='https://i.pravatar.cc/150?img=9', featured=True),
            Testimonial(name='Michael Okonkwo', role='Engineering Lead', company='CloudScale Systems', content='Sudais rebuilt our entire backend infrastructure in Flask with zero downtime migration. The new system is 3x faster and costs 40% less to run. Genuinely one of the best engineers we\'ve contracted.', rating=5, avatar_url='https://i.pravatar.cc/150?img=17', featured=True),
        ]
        db.session.add_all(testimonials)

    # Seed blog posts
    if BlogPost.query.count() == 0:
        posts = [
            BlogPost(title='Building Production-Ready ML Pipelines with Python', slug='building-production-ready-ml-pipelines', excerpt='A deep dive into designing, building, and deploying machine learning pipelines that scale from prototype to production.', content='<p>Building machine learning systems that actually work in production is a fundamentally different challenge than getting a model to perform well in a notebook. In this post, I\'ll share the architecture patterns and tooling decisions I\'ve refined over dozens of production ML projects.</p><h2>The Gap Between Research and Production</h2><p>Most ML tutorials end at model training. Production systems need data pipelines, model versioning, monitoring, retraining triggers, and graceful degradation strategies. Each of these is a non-trivial engineering problem.</p><h2>Architecture Overview</h2><p>A production ML pipeline consists of: data ingestion, feature engineering, model training, validation, deployment, and monitoring. Each stage needs to be independently testable, replaceable, and observable.</p>', category='machine-learning', tags='Python,Machine Learning,MLOps,Flask', image_url='https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?w=800&auto=format&fit=crop', published=True, read_time=8),
            BlogPost(title='Flask at Scale: Architecture Patterns for High-Traffic APIs', slug='flask-at-scale-architecture-patterns', excerpt='How to architect Flask applications that handle millions of requests per day without breaking a sweat.', content='<p>Flask is often dismissed as "not scalable" by developers who haven\'t pushed it to its limits. In reality, with the right architecture, Flask powers APIs handling millions of requests per day. Here\'s how to do it.</p><h2>The Foundation: Application Factory Pattern</h2><p>Never instantiate your Flask app at module level. Use the application factory pattern to create instances with different configurations for testing, development, and production.</p><h2>Database Connection Pooling</h2><p>SQLAlchemy\'s connection pool is your best friend. Configure pool_size, max_overflow, and pool_recycle to match your traffic patterns and database server limits.</p>', category='web-development', tags='Flask,Python,API,Architecture', image_url='https://images.unsplash.com/photo-1518432031352-d6fc5c10da5a?w=800&auto=format&fit=crop', published=True, read_time=6),
            BlogPost(title='The Art of Technical SEO Writing That Converts', slug='art-of-technical-seo-writing', excerpt='How to write content that ranks on Google AND actually converts readers into paying customers — without sacrificing quality.', content='<p>Most SEO content reads like it was written for search engines, not humans. The irony is that Google\'s algorithms have evolved to the point where genuinely useful content outperforms keyword-stuffed articles. Here\'s the approach I use for content that does both.</p><h2>Intent-First Keyword Research</h2><p>Before writing a single word, understand why someone is searching for your target keyword. Are they researching, comparing, or ready to buy? The intent determines the entire structure of your content.</p>', category='tutorials', tags='SEO,Content Writing,Marketing', image_url='https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=800&auto=format&fit=crop', published=True, read_time=5),
        ]
        db.session.add_all(posts)

    db.session.commit()

app = create_app()

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
