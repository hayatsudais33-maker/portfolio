from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, BooleanField, IntegerField
from wtforms.validators import DataRequired, Optional

class BlogPostForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired()])
    excerpt = TextAreaField('Excerpt', validators=[Optional()])
    content = TextAreaField('Content (HTML)', validators=[DataRequired()])
    category = SelectField('Category', choices=[
        ('technology', 'Technology'),
        ('machine-learning', 'Machine Learning'),
        ('web-development', 'Web Development'),
        ('tutorials', 'Tutorials'),
        ('business', 'Business'),
        ('career', 'Career'),
    ])
    tags = StringField('Tags (comma-separated)', validators=[Optional()])
    image_url = StringField('Cover Image URL', validators=[Optional()])
    published = BooleanField('Published')
    read_time = IntegerField('Read Time (minutes)', default=5)
