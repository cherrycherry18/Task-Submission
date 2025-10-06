from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = 'Create an admin user with hardcoded credentials'

    def handle(self, *args, **options):
        # Check if admin user already exists
        if User.objects.filter(username='admin').exists():
            admin_user = User.objects.get(username='admin')
            self.stdout.write(
                self.style.WARNING(f'Admin user already exists: {admin_user.username}')
            )
            return

        # Create admin user
        admin_user = User.objects.create_user(
            username='admin',
            email='admin@socrp.com',
            password='admin123',
            is_staff=True,
            is_superuser=True,
            is_active=True,
            is_email_verified=True,  # Skip email verification for admin
            first_name='Admin',
            last_name='User'
        )
        
        self.stdout.write(
            self.style.SUCCESS(f'Admin user created successfully: {admin_user.username}')
        )
        self.stdout.write(f'Username: {admin_user.username}')
        self.stdout.write(f'Password: admin123')
        self.stdout.write(f'Email: {admin_user.email}')

