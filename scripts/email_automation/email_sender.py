#!/usr/bin/env python3
"""
Email Automation - Send bulk emails with templates
Part of Awesome Python Automation
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path
import csv
import time

class EmailSender:
    """Send personalized emails to multiple recipients."""
    
    def __init__(self, smtp_server, smtp_port, username, password):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password
        self.server = None
    
    def connect(self):
        """Connect to SMTP server."""
        try:
            self.server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            self.server.starttls()
            self.server.login(self.username, self.password)
            print(f"Connected to {self.smtp_server}")
        except Exception as e:
            print(f"Connection failed: {e}")
            raise
    
    def disconnect(self):
        """Disconnect from SMTP server."""
        if self.server:
            self.server.quit()
            print("Disconnected from SMTP server")
    
    def create_message(self, from_email, to_email, subject, body, attachments=None):
        """Create email message."""
        msg = MIMEMultipart()
        msg['From'] = from_email
        msg['To'] = to_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Add attachments
        if attachments:
            for file_path in attachments:
                path = Path(file_path)
                if path.exists():
                    with open(path, 'rb') as f:
                        part = MIMEBase('application', 'octet-stream')
                        part.set_payload(f.read())
                    
                    encoders.encode_base64(part)
                    part.add_header(
                        'Content-Disposition',
                        f'attachment; filename={path.name}'
                    )
                    msg.attach(part)
        
        return msg
    
    def send_email(self, from_email, to_email, subject, body, attachments=None):
        """Send a single email."""
        if not self.server:
            raise ValueError("Connect first with connect()")
        
        msg = self.create_message(from_email, to_email, subject, body, attachments)
        
        try:
            self.server.send_message(msg)
            print(f"✓ Sent to {to_email}")
            return True
        except Exception as e:
            print(f"✗ Failed to send to {to_email}: {e}")
            return False
    
    def send_bulk(self, from_email, recipients_file, subject_template, body_template, delay=1):
        """
        Send bulk emails from CSV file.
        
        CSV format: email,name,custom_field1,custom_field2,...
        Templates use {email}, {name}, {custom_field1}, etc.
        """
        if not self.server:
            raise ValueError("Connect first with connect()")
        
        # Load recipients
        recipients = []
        with open(recipients_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            recipients = list(reader)
        
        print(f"Loaded {len(recipients)} recipients")
        
        sent_count = 0
        failed_count = 0
        
        for recipient in recipients:
            # Personalize subject and body
            subject = subject_template.format(**recipient)
            body = body_template.format(**recipient)
            
            # Send email
            success = self.send_email(from_email, recipient['email'], subject, body)
            
            if success:
                sent_count += 1
            else:
                failed_count += 1
            
            # Delay to avoid rate limiting
            time.sleep(delay)
        
        print(f"\nBulk email summary:")
        print(f"  Sent: {sent_count}")
        print(f"  Failed: {failed_count}")
        print(f"  Total: {len(recipients)}")
        
        return sent_count, failed_count

if __name__ == "__main__":
    import sys
    
    print("Email Automation Script")
    print("=" * 50)
    print("\nUsage Example:")
    print("```python")
    print("sender = EmailSender('smtp.gmail.com', 587, 'your@email.com', 'password')")
    print("sender.connect()")
    print("")
    print("# Send single email")
    print("sender.send_email(")
    print("    from_email='your@email.com',")
    print("    to_email='recipient@email.com',")
    print("    subject='Hello {name}',")
    print("    body='Dear {name}, this is a test email.',")
    print("    attachments=['file.pdf']")
    print(")")
    print("")
    print("# Send bulk emails")
    print("sender.send_bulk(")
    print("    from_email='your@email.com',")
    print("    recipients_file='recipients.csv',")
    print("    subject_template='Hello {name}',")
    print("    body_template='Dear {name}, welcome!',")
    print("    delay=1")
    print(")")
    print("")
    print("sender.disconnect()")
    print("```")
    print("\nCSV format for bulk emails:")
    print("email,name,company")
    print("john@example.com,John,Acme Corp")
    print("jane@example.com,Jane,Tech Inc")
