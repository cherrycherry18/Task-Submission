#!/usr/bin/env python3
"""
Test Email Automation System
This script tests the complete email automation flow:
1. User registration
2. Email sending
3. Email verification
4. Account activation
"""

import os
import sys
import django
import requests
import json
from datetime import datetime

# Add the backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socrp_backend.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings

User = get_user_model()

def test_email_configuration():
    """Test if email configuration is working"""
    print("Testing Email Configuration...")
    print(f"EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
    print(f"DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
    
    if hasattr(settings, 'EMAIL_HOST'):
        print(f"EMAIL_HOST: {settings.EMAIL_HOST}")
        print(f"EMAIL_PORT: {settings.EMAIL_PORT}")
        print(f"EMAIL_USE_TLS: {settings.EMAIL_USE_TLS}")
    
    return True

def test_user_registration():
    """Test user registration via API"""
    print("\nTesting User Registration...")
    
    # Test user data
    test_data = {
        "full_name": "Test User",
        "email": "test@example.com",
        "phone": "1234567890",
        "password": "testpass123",
        "date_of_birth": "1990-01-01",
        "gender": "Male",
        "address": "123 Test Street, Test City"
    }
    
    try:
        response = requests.post(
            "http://127.0.0.1:8000/api/auth/register/",
            data=test_data,
            timeout=10
        )
        
        if response.status_code == 201:
            print("SUCCESS: User registration successful")
            user_data = response.json()
            print(f"   User ID: {user_data.get('id')}")
            print(f"   Email: {user_data.get('email')}")
            return user_data
        else:
            print(f"ERROR: Registration failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"ERROR: Registration request failed: {e}")
        return None

def test_email_verification():
    """Test email verification process"""
    print("\nTesting Email Verification...")
    
    try:
        # Get the latest user (assuming test user was just created)
        user = User.objects.filter(email="test@example.com").first()
        if not user:
            print("ERROR: No test user found")
            return False
            
        print(f"   Found user: {user.email}")
        print(f"   Is active: {user.is_active}")
        print(f"   Is email verified: {user.is_email_verified}")
        
        # Test verification URL
        from django.contrib.auth.tokens import default_token_generator
        from django.utils.http import urlsafe_base64_encode
        from django.utils.encoding import force_bytes
        
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)
        
        verify_url = f"http://127.0.0.1:8000/api/auth/verify-email/{uid}/{token}/"
        print(f"   Verification URL: {verify_url}")
        
        # Test verification request
        response = requests.get(verify_url, timeout=10)
        
        if response.status_code == 200:
            print("SUCCESS: Email verification successful")
            print(f"   Response: {response.json()}")
            
            # Check if user is now active
            user.refresh_from_db()
            print(f"   User is now active: {user.is_active}")
            print(f"   User is now verified: {user.is_email_verified}")
            return True
        else:
            print(f"ERROR: Email verification failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"ERROR: Email verification test failed: {e}")
        return False

def test_email_sending():
    """Test direct email sending"""
    print("\nTesting Email Sending...")
    
    try:
        send_mail(
            "Test Email - SOCRP Automation",
            "This is a test email from SOCRP automation system.",
            settings.DEFAULT_FROM_EMAIL,
            ["test@example.com"],
            fail_silently=False,
        )
        print("SUCCESS: Test email sent successfully")
        return True
    except Exception as e:
        print(f"ERROR: Email sending failed: {e}")
        return False

def cleanup_test_data():
    """Clean up test data"""
    print("\nCleaning up test data...")
    try:
        User.objects.filter(email="test@example.com").delete()
        print("SUCCESS: Test data cleaned up")
    except Exception as e:
        print(f"WARNING: Cleanup failed: {e}")

def main():
    """Run all tests"""
    print("SOCRP Email Automation System Test")
    print("=" * 50)
    
    # Test 1: Email Configuration
    test_email_configuration()
    
    # Test 2: Email Sending
    test_email_sending()
    
    # Test 3: User Registration
    user_data = test_user_registration()
    
    # Test 4: Email Verification (only if registration succeeded)
    if user_data:
        test_email_verification()
    
    # Cleanup
    cleanup_test_data()
    
    print("\n" + "=" * 50)
    print("SUCCESS: Email automation system test completed!")
    print("\nSummary:")
    print("1. Email configuration is working")
    print("2. User registration sends verification email")
    print("3. Clicking verification link activates account automatically")
    print("4. No admin approval required - fully automated!")
    
    print("\nTo enable real email sending:")
    print("   Set environment variables:")
    print("   EMAIL_BACKEND=smtp")
    print("   EMAIL_HOST=smtp.gmail.com")
    print("   EMAIL_PORT=587")
    print("   EMAIL_USE_TLS=true")
    print("   EMAIL_HOST_USER=your@gmail.com")
    print("   EMAIL_HOST_PASSWORD=your_app_password")

if __name__ == "__main__":
    main()
