#!/usr/bin/env python3
"""
Email Automation Setup Script for SOCRP
This script helps you configure Gmail SMTP to send real verification emails.
"""

import os
import sys
from pathlib import Path

def setup_email_automation():
    print("🔧 SOCRP Email Automation Setup")
    print("=" * 50)
    
    # Get Gmail credentials
    print("\n📧 Gmail SMTP Configuration")
    print("To send real emails, you need Gmail App Password:")
    print("1. Go to https://myaccount.google.com/")
    print("2. Security → 2-Step Verification (enable if needed)")
    print("3. App passwords → Mail → Other → 'SOCRP App'")
    print("4. Copy the 16-character password")
    
    gmail = input("\nEnter your Gmail address: ").strip()
    app_password = input("Enter your Gmail App Password (16 characters): ").strip()
    
    if not gmail or not app_password:
        print("❌ Gmail and App Password are required!")
        return False
    
    if len(app_password) != 16:
        print("⚠️  App Password should be 16 characters long")
        return False
    
    # Update settings.py
    settings_path = Path("backend/socrp_backend/settings.py")
    
    if not settings_path.exists():
        print("❌ settings.py not found!")
        return False
    
    # Read current settings
    with open(settings_path, 'r') as f:
        content = f.read()
    
    # Update email configuration
    new_content = content.replace(
        'EMAIL_HOST_USER = "your-gmail@gmail.com"',
        f'EMAIL_HOST_USER = "{gmail}"'
    ).replace(
        'EMAIL_HOST_PASSWORD = "your-16-char-app-password"',
        f'EMAIL_HOST_PASSWORD = "{app_password}"'
    )
    
    # Write updated settings
    with open(settings_path, 'w') as f:
        f.write(new_content)
    
    print("\n✅ Email configuration updated!")
    print(f"📧 Gmail: {gmail}")
    print("🔐 App Password: [CONFIGURED]")
    
    # Test email sending
    print("\n🧪 Testing email configuration...")
    
    try:
        import django
        import os
        sys.path.append('backend')
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socrp_backend.settings')
        django.setup()
        
        from django.core.mail import send_mail
        from django.conf import settings
        
        # Test email
        send_mail(
            'SOCRP Email Test',
            'This is a test email from SOCRP system.',
            settings.DEFAULT_FROM_EMAIL,
            [gmail],
            fail_silently=False,
        )
        
        print("✅ Test email sent successfully!")
        print(f"📬 Check your inbox: {gmail}")
        
    except Exception as e:
        print(f"❌ Email test failed: {e}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure 2-Step Verification is enabled")
        print("2. Generate a new App Password")
        print("3. Check your internet connection")
        return False
    
    print("\n🎉 Email automation is now configured!")
    print("📋 Next steps:")
    print("1. Start Django server: python manage.py runserver")
    print("2. Register a new user")
    print("3. Check the registered email for verification link")
    
    return True

if __name__ == "__main__":
    setup_email_automation()

