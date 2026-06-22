from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, BooleanField, IntegerField
from wtforms.validators import DataRequired, Optional, URL

class ProjectForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired()])
    description = TextAreaField('Short Description', validators=[DataRequired()])
    long_description = TextAreaField('Full Description', validators=[Optional()])
    category = SelectField('Category', choices=[
        ('web-development', 'Web Development'),
        ('machine-learning', 'Machine Learning'),
        ('content-writing', 'Content Writing'),
        ('automation', 'Automation'),
        ('api', 'API Development'),
    ])
    technologies = StringField('Technologies (comma-separated)', validators=[Optional()])
    image_url = StringField('Image URL', validators=[Optional()])
    live_url = StringField('Live Demo URL', validators=[Optional()])
    github_url = StringField('GitHub URL', validators=[Optional()])
    featured = BooleanField('Featured Project')
    order = IntegerField('Display Order', default=0)
