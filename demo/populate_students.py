import os
import django
import random

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'demodjango.settings')
django.setup()

from demo.models import Student

def populate_students(n=10):
    """Populate the database with sample student data"""
    names = ["Kvn", "Arjun", "Priya", "Rahul", "Meera", "Anita", "Vikram", "Sneha", "Ravi", "Pooja"]

    print(f"Creating {n} sample students...")

    for i in range(n):
        name = random.choice(names)
        age = random.randint(18, 30)
        email = f"{name.lower()}{i}@example.com"

        # Create student
        student = Student.objects.create(
            name=name,
            age=age,
            email=email
        )

        print(f"  ✓ Created: {student.name} (Age: {student.age}, Email: {student.email})")

if __name__ == '__main__':
    print("🚀 Starting database population...")
    populate_students(20)   # creates 20 random students
    print("✅ Database populated successfully!")
    print("📊 You can now view the students in Django Admin at: http://127.0.0.1:8000/admin/")
