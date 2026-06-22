# Sudais Hayat — Portfolio Website

A production-ready Flask portfolio with Three.js 3D hero, admin dashboard, blog, and contact system.

## Quick Start

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment variables
cp .env.example .env
# Edit .env with your values

# 4. Run the app
python app.py
```

Visit: http://localhost:5000
Admin: http://localhost:5000/auth/login
Default credentials: admin / admin123  ← CHANGE IN .env BEFORE DEPLOYING

---

## Environment Variables (.env)

| Variable | Description |
|---|---|
| SECRET_KEY | Random secret key for sessions |
| DATABASE_URL | SQLite default, or PostgreSQL URL |
| MAIL_USERNAME | Gmail address for contact form |
| MAIL_PASSWORD | Gmail App Password |
| ADMIN_EMAIL | Admin notification email |
| ADMIN_USERNAME | Admin login username |
| ADMIN_PASSWORD | Admin login password |

---

## Deployment

### Render (Free)
1. Push to GitHub
2. New Web Service → connect repo
3. Build: `pip install -r requirements.txt`
4. Start: `gunicorn app:app`
5. Add environment variables in dashboard

### Railway
1. `railway init` → `railway up`
2. Set env vars via Railway dashboard

### PythonAnywhere
1. Upload files via Files tab
2. Create virtual env, install requirements
3. Configure WSGI to point to `app:app`

### VPS (Ubuntu)
```bash
gunicorn --workers 4 --bind 0.0.0.0:8000 app:app
# Nginx reverse proxy to port 8000
```

---

## Admin Dashboard
- `/admin/` — Stats overview
- `/admin/projects` — Manage portfolio projects
- `/admin/blog` — Create/edit/delete blog posts
- `/admin/testimonials` — Manage client testimonials
- `/admin/contacts` — View contact submissions

## Tech Stack
- **Backend**: Flask, SQLAlchemy, Flask-Login, Flask-WTF
- **Frontend**: HTML5, CSS3 (custom), Vanilla JS
- **3D**: Three.js (r128)
- **Animations**: GSAP 3 + ScrollTrigger
- **DB**: SQLite (dev) / PostgreSQL (prod)
- **Deploy**: Gunicorn + Nginx / Render / Railway
