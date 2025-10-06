#!/usr/bin/env python3
"""
Test Email Configuration for SOCRP
This script tests the email configuration by sending a test email.
"""

import os
import sys
import django

# Add the backend directory to Python path
sys.path.append('backend')

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socrp_backend.settings')
django.setup()

from django.core.mail import send_mail
from django.conf import settings

def test_email():
    print("=" * 60)
    print("Testing Email Configuration")
    print("=" * 60)
    print()
    
    # Get test email address
    test_email = input("Enter email address to send test email to: ").strip()
    
    if not test_email:
        print("No email address provided. Exiting.")
        return
    
    print(f"\nSending test email to: {test_email}")
    print(f"Email backend: {settings.EMAIL_BACKEND}")
    print()
    
    try:
        # Send test email
        send_mail(
            subject='SOCRP Email Test',
            message='''
Hello!

This is a test email from your SOCRP system.

If you receive this email, your email configuration is working correctly!

Email Configuration Details:
- Backend: {backend}
- Host: {host}
- Port: {port}

Best regards,
SOCRP System
            '''.format(
                backend=settings.EMAIL_BACKEND,
                host=getattr(settings, 'EMAIL_HOST', 'N/A'),
                port=getattr(settings, 'EMAIL_PORT', 'N/A')
            ),
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@socrp.local'),
            recipient_list=[test_email],
            fail_silently=False,
        )
        
        print("✅ SUCCESS: Test email sent successfully!")
        print()
        
        if 'console' in settings.EMAIL_BACKEND:
            print("📧 Email was printed to console (check terminal output above)")
        elif 'file' in settings.EMAIL_BACKEND:
            print("📁 Email was saved to file (check sent_emails directory)")
        else:
            print("📧 Email was sent via SMTP (check your inbox)")
        
        print()
        print("Your email configuration is working correctly!")
        
    except Exception as e:
        print(f"❌ ERROR: Failed to send test email: {e}")
        print()
        print("Troubleshooting:")
        print("1. Check your email configuration in settings.py")
        print("2. For Gmail: Make sure you're using App Password, not regular password")
        print("3. For Gmail: Enable 2-Step Verification first")
        print("4. Check your internet connection")

if __name__ == "__main__":
    test_email()