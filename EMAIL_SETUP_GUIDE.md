# Email Setup Guide for SOCRP

## Problem
Currently, email verification links are being sent to the console instead of the actual registered email addresses.

## Solution
Configure the email backend to send real emails to users.

## Quick Setup Options

### Option 1: Gmail SMTP (Recommended for Real Emails)

1. **Get Gmail App Password:**
   - Go to: https://myaccount.google.com/
   - Security → 2-Step Verification (enable if needed)
   - App passwords → Mail → Other → 'SOCRP App'
   - Copy the 16-character password

2. **Configure Gmail:**
   ```bash
   python configure_email.py
   ```
   - Choose option 1 (Gmail SMTP)
   - Enter your Gmail address
   - Enter your 16-character App Password

3. **Test Configuration:**
   ```bash
   python test_email.py
   ```

### Option 2: Console Output (For Testing)

1. **Configure Console Output:**
   ```bash
   python configure_email.py
   ```
   - Choose option 2 (Console output)
   - Emails will be printed to terminal

### Option 3: File Output (For Testing)

1. **Configure File Output:**
   ```bash
   python configure_email.py
   ```
   - Choose option 3 (File output)
   - Emails will be saved to `backend/sent_emails/` directory

## Manual Configuration

If you prefer to configure manually, edit `backend/socrp_backend/settings.py`:

### For Gmail SMTP:
```python
EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp.gmail.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = "your-gmail@gmail.com"
EMAIL_HOST_PASSWORD = "your-16-char-app-password"
DEFAULT_FROM_EMAIL = "noreply@socrp.local"
```

### For Console Output:
```python
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
```

### For File Output:
```python
EMAIL_BACKEND = "django.core.mail.backends.filebased.EmailBackend"
EMAIL_FILE_PATH = BASE_DIR / "sent_emails"
```

## Testing

1. **Start the servers:**
   ```bash
   cd backend && python manage.py runserver
   cd frontend && npm start -- --port 3001
   ```

2. **Register a new user:**
   - Go to: http://localhost:3001
   - Click "Register"
   - Fill out the form
   - Submit

3. **Check for verification email:**
   - If using Gmail SMTP: Check your email inbox
   - If using console: Check terminal output
   - If using file: Check `backend/sent_emails/` directory

## Troubleshooting

### Gmail Issues:
- Make sure 2-Step Verification is enabled
- Use App Password, not regular password
- Check that Gmail address is correct

### General Issues:
- Check internet connection
- Verify email configuration in settings.py
- Check Django server logs for errors

## Current Status

✅ **Registration Form**: Complete with all required fields  
✅ **Email Verification**: Backend ready to send emails  
✅ **Membership ID**: Auto-generated in SOCRP-YYYY-XXXXX format  
✅ **Account Activation**: Automatic after email verification  
⏳ **Email Configuration**: Needs to be set up for real email sending  

## Next Steps

1. Run `python configure_email.py` to set up email
2. Test with `python test_email.py`
3. Register a new user to test the complete flow
4. Verify that emails are sent to the correct addresses