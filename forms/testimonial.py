from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, IntegerField, BooleanField
from wtforms.validators import DataRequired, Optional, NumberRange

class TestimonialForm(FlaskForm):
    name = StringField('Client Name', validators=[DataRequired()])
    role = StringField('Role/Title', validators=[Optional()])
    company = StringField('Company', validators=[Optional()])
    content = TextAreaField('Testimonial', validators=[DataRequired()])
    rating = IntegerField('Rating (1-5)', default=5, validators=[NumberRange(min=1, max=5)])
    avatar_url = StringField('Avatar URL', validators=[Optional()])
    featured = BooleanField('Featured', default=True)
