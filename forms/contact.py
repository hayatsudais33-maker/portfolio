from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, EmailField
from wtforms.validators import DataRequired, Email, Length

class ContactForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    service = SelectField('Service', choices=[
        ('', 'Select a Service'),
        ('web-development', 'Custom Website Development'),
        ('web-app', 'Web Application'),
        ('ml-ai', 'Machine Learning / AI Solution'),
        ('automation', 'Automation System'),
        ('api', 'API Development'),
        ('content', 'Content Writing / SEO'),
        ('consulting', 'IT Consulting'),
        ('saas', 'SaaS Development'),
        ('other', 'Other'),
    ])
    budget = SelectField('Budget', choices=[
        ('', 'Select Budget Range'),
        ('under-500', 'Under $500'),
        ('500-1000', '$500 – $1,000'),
        ('1000-5000', '$1,000 – $5,000'),
        ('5000-10000', '$5,000 – $10,000'),
        ('10000+', '$10,000+'),
    ])
    message = TextAreaField('Message', validators=[DataRequired(), Length(min=10, max=2000)])
