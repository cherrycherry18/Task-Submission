#!/usr/bin/env python3
"""
Quick Email Configuration for SOCRP
Run this script to configure real email sending.
"""

def configure_email():
    print("🔧 SOCRP Email Configuration")
    print("=" * 40)
    
    print("\n📧 To send real emails, you need:")
    print("1. Gmail account with 2-Step Verification enabled")
    print("2. Gmail App Password (16 characters)")
    
    print("\n🔗 Get Gmail App Password:")
    print("1. Go to: https://myaccount.google.com/")
    print("2. Security → 2-Step Verification")
    print("3. App passwords → Mail → Other")
    print("4. Name: 'SOCRP App'")
    print("5. Copy the 16-character password")
    
    gmail = input("\n📧 Your Gmail address: ").strip()
    app_password = input("🔐 Gmail App Password (16 chars): ").strip()
    
    if not gmail or not app_password:
        print("❌ Both Gmail and App Password are required!")
        return
    
    if len(app_password) != 16:
        print("❌ App Password must be exactly 16 characters!")
        return
    
    # Update settings.py
    settings_content = f'''# Email Configuration - Real Gmail SMTP
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "{gmail}"
EMAIL_HOST_PASSWORD = "{app_password}"
DEFAULT_FROM_EMAIL = "noreply@socrp.local"

# Console backend (commented out for real emails)
# EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
'''
    
    print(f"\n✅ Configuration ready!")
    print(f"📧 Gmail: {gmail}")
    print("🔐 App Password: [CONFIGURED]")
    
    print("\n📝 Add this to your backend/socrp_backend/settings.py:")
    print("-" * 50)
    print(settings_content)
    print("-" * 50)
    
    print("\n🚀 After updating settings.py:")
    print("1. Start server: python manage.py runserver")
    print("2. Register a new user")
    print("3. Check email for verification link!")

if __name__ == "__main__":
    configure_email()

