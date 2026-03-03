import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time

def send_email(smtp_server, smtp_port, sender_email, sender_password, receiver_email, subject, body):
    """
    Sends a single email using SMTP and TLS.
    """
    try:
        # Create a message object
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = receiver_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        # Set up the server connection
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        
        # Log in and send the email
        server.login(sender_email, sender_password)
        server.send_message(msg)
        server.quit()
        return True, "Email sent successfully!"
    except smtplib.SMTPAuthenticationError:
        return False, "Authentication Failed (535): Incorrect password or App Password required. If using Gmail, please use an 'App Password'."
    except Exception as e:
        return False, str(e)

def batch_send_emails(smtp_server, smtp_port, sender_email, sender_password, recipients, subject, body_template):
    """
    Sends personalized emails to a batch of recipients.
    recipients: List of email addresses.
    body_template: A string template that can be used for personalization.
    For simplicity, replacing tokens like {email} or {name} if possible.
    """
    results = []
    for email in recipients:
        # Personalization (Simple example: replacing {email} with actual email)
        personalized_body = body_template.replace("{email}", email)
        
        success, message = send_email(smtp_server, smtp_port, sender_email, sender_password, email, subject, personalized_body)
        results.append({"email": email, "status": success, "message": message})
        
        # Add basic delay to prevent spam flagging
        time.sleep(1)
        
    return results
