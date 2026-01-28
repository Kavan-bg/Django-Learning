import os
import django
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'demodjango.settings')
django.setup()

from demo.models import User   # ✅ use the right model

def populate_users(n=10):
    """Populate the database with sample user data"""
    first_names = ["Kvn", "Arjun", "Priya", "Rahul", "Meera"]
    last_names = ["Sharma", "Nair", "Reddy", "Patel", "Khan"]

    print(f"Creating {n} sample users...")

    for i in range(n):
        first = random.choice(first_names)
        last = random.choice(last_names)
        email = f"{first.lower()}{last.lower()}{i}@example.com"

        user = User.objects.create(
            first_name=first,
            last_name=last,
            email=email
        )

        print(f"  ✓ Created: {user.first_name} {user.last_name} ({user.email})")

if __name__ == '__main__':
    print("🚀 Starting user population...")
    populate_users(20)   # creates 20 random users
    print("✅ Users populated successfully!")
    print("📊 You can now view the users in Django Admin at: http://127.0.0.1:8000/admin/")
