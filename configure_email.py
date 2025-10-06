#!/usr/bin/env python3
"""
Email Configuration for SOCRP
This script helps you configure email settings for sending verification emails.
"""

import os
import re

def configure_email():
    print("=" * 60)
    print("Email Configuration for SOCRP")
    print("=" * 60)
    print()
    print("Choose your email configuration:")
    print("1. Gmail SMTP (sends real emails)")
    print("2. Console output (for testing)")
    print("3. File output (saves emails to files)")
    print()
    
    while True:
        choice = input("Enter your choice (1-3): ").strip()
        if choice in ['1', '2', '3']:
            break
        print("Please enter 1, 2, or 3")
    
    settings_path = "backend/socrp_backend/settings.py"
    
    try:
        with open(settings_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if choice == '1':  # Gmail SMTP
            print("\nGmail SMTP Configuration")
            print("-" * 30)
            print("You need a Gmail App Password:")
            print("1. Go to: https://myaccount.google.com/")
            print("2. Security -> 2-Step Verification (enable if needed)")
            print("3. App passwords -> Mail -> Other -> 'SOCRP App'")
            print("4. Copy the 16-character password")
            print()
            
            # Get Gmail address
            while True:
                gmail = input("Enter your Gmail address: ").strip()
                if re.match(r'^[a-zA-Z0-9._%+-]+@gmail\.com$', gmail):
                    break
                print("Please enter a valid Gmail address (e.g., yourname@gmail.com)")
            
            # Get App Password
            while True:
                app_password = input("Enter your 16-character App Password: ").strip()
                if len(app_password.replace(' ', '')) == 16:
                    break
                print("App Password should be 16 characters (e.g., abcd efgh ijkl mnop)")
            
            # Update settings for Gmail
            gmail_config = f'''# Email Configuration - Gmail SMTP
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "{gmail}"
EMAIL_HOST_PASSWORD = "{app_password}"
DEFAULT_FROM_EMAIL = "noreply@socrp.local"

# Console backend (commented out)
# EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# File backend (commented out)
# EMAIL_BACKEND = "django.core.mail.backends.filebased.EmailBackend"
# EMAIL_FILE_PATH = BASE_DIR / "sent_emails"'''
            
        elif choice == '2':  # Console output
            print("\nConsole Output Configuration")
            print("-" * 30)
            print("Emails will be printed to the console/terminal.")
            print("This is useful for testing and development.")
            
            console_config = f'''# Email Configuration - Console Output
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Gmail SMTP (commented out)
# EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
# EMAIL_HOST = "smtp.gmail.com"
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = "your-gmail@gmail.com"
# EMAIL_HOST_PASSWORD = "your-16-char-app-password"
# DEFAULT_FROM_EMAIL = "noreply@socrp.local"

# File backend (commented out)
# EMAIL_BACKEND = "django.core.mail.backends.filebased.EmailBackend"
# EMAIL_FILE_PATH = BASE_DIR / "sent_emails"'''
            
        else:  # File output
            print("\nFile Output Configuration")
            print("-" * 30)
            print("Emails will be saved to files in the 'sent_emails' directory.")
            print("This is useful for testing and development.")
            
            file_config = f'''# Email Configuration - File Output
EMAIL_BACKEND = "django.core.mail.backends.filebased.EmailBackend"
EMAIL_FILE_PATH = BASE_DIR / "sent_emails"

# Gmail SMTP (commented out)
# EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
# EMAIL_HOST = "smtp.gmail.com"
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = "your-gmail@gmail.com"
# EMAIL_HOST_PASSWORD = "your-16-char-app-password"
# DEFAULT_FROM_EMAIL = "noreply@socrp.local"

# Console backend (commented out)
# EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"'''
        
        # Replace the email configuration section
        import re
        pattern = r'# Email Configuration.*?(?=\n# CORS|\n# REST Framework|\Z)'
        content = re.sub(pattern, gmail_config if choice == '1' else (console_config if choice == '2' else file_config), content, flags=re.DOTALL)
        
        with open(settings_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print()
        print("SUCCESS: Email configuration updated!")
        print()
        
        if choice == '1':
            print("Gmail SMTP is now configured!")
            print("Test the system:")
            print("1. Start Django server: cd backend && python manage.py runserver")
            print("2. Start frontend: cd frontend && npm start")
            print("3. Register a new user")
            print("4. Check email inbox for verification email")
            print(f"Test with email: {gmail}")
        elif choice == '2':
            print("Console output is now configured!")
            print("Emails will be printed to the terminal when you register users.")
        else:
            print("File output is now configured!")
            print("Emails will be saved to 'backend/sent_emails/' directory.")
            print("Create the directory if it doesn't exist.")
        
        return True
        
    except Exception as e:
        print(f"ERROR: Failed to update settings: {e}")
        return False

if __name__ == "__main__":
    configure_email()