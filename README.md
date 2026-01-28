# Django Learning Project

A comprehensive Django learning platform where you can organize your learning journey with categories, notes, and file uploads.

## 🎯 Project Overview

This is a Django learning website built as a practical project to implement Django concepts step by step. It features user authentication, learning categories, notes with file uploads, and a clean, modern UI.

## ✨ Features

- **User Authentication**
  - User registration with secure password hashing
  - Login/Logout functionality
  - Session management
  - Protected routes with `@login_required` decorator

- **Learning Management**
  - Create learning categories (e.g., "Django Basics", "Authentication", "Models")
  - Add notes with text content
  - Upload learning materials (PDFs, images, etc.)
  - Full CRUD operations (Create, Read, Update, Delete)
  - User-specific content (users can only manage their own categories/notes)

- **Modern UI**
  - Clean, responsive design
  - Gradient backgrounds
  - Professional form styling
  - Mobile-friendly layout

## 🛠️ Technologies Used

- **Backend:** Django 5.2.1
- **Database:** SQLite (development)
- **Frontend:** HTML, CSS
- **Python:** 3.x

## 📁 Project Structure

```
Django_Learning/
├── accounts/          # Authentication app (register, login, logout)
├── core/              # Core app (home, dashboard)
├── learning/          # Learning app (categories, notes, file uploads)
├── demo/              # Demo app (legacy)
├── Django_Learning/  # Project settings
├── templates/         # Base templates
├── media/             # User uploaded files
└── manage.py         # Django management script
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Navigate to Project Directory

```bash
cd Django_Learning
```

### Step 2: Create Virtual Environment (if not already created)

```bash
# Windows
python -m venv ..\env
..\env\Scripts\activate

# Linux/Mac
python3 -m venv ../env
source ../env/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install django
```

Or if you have a requirements.txt:

```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

This allows you to access the Django admin panel at `/admin/`

### Step 6: Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 📝 Usage

### Getting Started

1. **Register a New Account**
   - Go to `/accounts/register/`
   - Fill in the registration form
   - You'll be automatically logged in after registration

2. **Login**
   - Go to `/accounts/login/`
   - Enter your credentials

3. **Create Learning Categories**
   - Click "My Learning" in the navbar
   - Click "Create Category"
   - Add a name and optional description

4. **Add Notes**
   - Go to a category
   - Click "Add Note"
   - Add title, content, and optionally upload a file

## 🔗 Important URLs

- **Home:** `/`
- **Dashboard:** `/dashboard/` (requires login)
- **Register:** `/accounts/register/`
- **Login:** `/accounts/login/`
- **Logout:** `/accounts/logout/`
- **My Learning:** `/learning/categories/` (requires login)
- **Admin Panel:** `/admin/` (requires superuser)

## 🔐 Security Features

- Password hashing (PBKDF2 algorithm)
- CSRF protection on all forms
- User authentication required for protected pages
- Permission checks (users can only edit/delete their own content)
- Secure file upload handling

## 📦 Deployment Notes

### For Production Deployment:

1. **Update Settings:**
   - Set `DEBUG = False`
   - Set `ALLOWED_HOSTS = ['yourdomain.com']`
   - Use environment variables for `SECRET_KEY`
   - Configure proper database (PostgreSQL recommended)
   - Set up static files collection
   - Configure media files serving

2. **Static Files:**
   ```bash
   python manage.py collectstatic
   ```

3. **Environment Variables:**
   - Never commit `SECRET_KEY` to version control
   - Use `.env` file or environment variables

4. **Database:**
   - Use PostgreSQL or MySQL for production
   - Update `DATABASES` in `settings.py`

## 🧪 Testing

To run tests:

```bash
python manage.py test
```

## 📚 Learning Resources

This project implements:
- Django Models and Relationships (ForeignKey)
- Forms and ModelForms
- User Authentication
- File Uploads
- CRUD Operations
- Template Inheritance
- URL Routing and Namespacing
- Security Best Practices

## 🤝 Contributing

This is a learning project. Feel free to:
- Add new features
- Improve UI/UX
- Fix bugs
- Add tests
- Improve documentation

## 📄 License

This project is for educational purposes.

## 👤 Author

Built as part of Django learning journey.

## 🙏 Acknowledgments

- Django Documentation
- Udemy Django Course

---

**Note:** This is a learning project. For production use, ensure proper security measures, database configuration, and deployment practices are followed.
