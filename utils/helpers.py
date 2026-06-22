import re
from flask_mail import Message
from extensions import mail
from flask import current_app

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    text = re.sub(r'^-+|-+$', '', text)
    return text

def send_contact_email(contact):
    try:
        msg = Message(
            subject=f'New Contact: {contact.name} – {contact.service}',
            sender=current_app.config['MAIL_USERNAME'],
            recipients=[current_app.config['ADMIN_EMAIL']],
            body=f"""
New contact form submission:

Name: {contact.name}
Email: {contact.email}
Service: {contact.service}
Budget: {contact.budget}

Message:
{contact.message}
            """
        )
        mail.send(msg)
        return True
    except Exception as e:
        current_app.logger.error(f'Email error: {e}')
        return False

def send_notification_email(to, subject, body):
    try:
        msg = Message(
            subject=subject,
            sender=current_app.config['MAIL_USERNAME'],
            recipients=[to],
            body=body
        )
        mail.send(msg)
        return True
    except Exception as e:
        current_app.logger.error(f'Email error: {e}')
        return False
