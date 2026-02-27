# 🚀 Session 2: Django Introduction

## 📚 Topics Covered

- **MVT Pattern**: Understanding Model-View-Template architecture
- **Project vs. App**: Structuring Django applications
- **Project Setup**: Using `django-admin startproject`
- **Server Basics**: Running and configuring the development server
- **Admin Interface**: Exploring Django's built-in admin panel

## ✅ Learning Outcomes

After this session, you'll be able to:

- ✨ Create a new Django project and app from scratch
- 🚀 Run the development server and explore it
- 🔄 Understand how requests flow through Django
- ⚙️ Modify configuration settings like `TIME_ZONE`
- 🔐 Access and use the Django admin interface

---

## 🔹 How Exactly Django Works? (MVT Pattern)

### Understanding the MVT Architecture

The **MVT (Model–View–Template)** pattern is Django's way of organizing web applications into three interconnected components:

| Component    | Role                                          |
| ------------ | --------------------------------------------- |
| **Model**    | Manages data and database operations          |
| **View**     | Handles business logic and request processing |
| **Template** | Displays data to the user in HTML             |

This separation keeps your project organized, maintainable, and scalable.

### Request-Response Flow (Step by Step)

**1. User Requests a URL**

```
http://127.0.0.1:8000/profile/
```

The user enters a URL in their browser to request a specific resource.

**2. Django Receives the Request**
Django acts as the central controller, accepting the request and forwarding it to the URL Dispatcher.

**3. URL Dispatcher Matches the URL**
Django checks `urls.py` to find which view should handle this request:

```python
path("profile/", views.profile)
```

**4. View Processes the Request**
The View is the core decision-maker:

```python
def profile(request):
    return render(request, "profile.html")
```

**5. View Queries the Model (If Needed)**

```python
students = Student.objects.all()
```

**6. Model Interacts with Database**
The Model retrieves/stores data from the database.

**7. View Passes Data to Template**

```python
return render(request, "profile.html", {"students": students})
```

**8. Template Renders HTML**

```html
<h1>Students</h1>
{{ students }}
```

**9. Response Sent to Browser**
Django sends the final HTML to display the webpage.

### Complete Request-Response Flow

```
Browser → URL → Dispatcher → View → Model → Database
                              ↓
                           Template
                              ↓
                            Browser
```

**Benefits of MVT:**

- ✅ Clear separation of concerns
- ✅ Easier debugging and testing
- ✅ Cleaner code structure
- ✅ Faster development
- ✅ Highly scalable

![Django MVT Pattern](<Screenshot 2026-01-27 084651.png>)

---

## 🔹 Django Project vs Django App

| Feature              | Project              | App                           |
| -------------------- | -------------------- | ----------------------------- |
| **Meaning**          | Entire website       | Feature module inside project |
| **Example**          | School Portal        | Students, Teachers, Accounts  |
| **Contains**         | Settings, URLs, Apps | Models, Views, Templates      |
| **Can exist alone?** | ❌ No                | ❌ No                         |
| **Reusable?**        | ❌ No                | ✅ Yes                        |
| **Created using**    | `startproject`       | `startapp`                    |

### Real Example

```
Project: college_portal
├── App: students
├── App: teachers
└── App: accounts
```

---

## 🔹 Create a Test Project & Run Server

### Prerequisites

Ensure Python 3.8+ is installed:

```bash
python --version
```

### Step 1️⃣ : Install Django

```bash
pip install django
```

### Step 2️⃣ : Create a New Project

```bash
django-admin startproject testproject
```

### Step 3️⃣ : Navigate to Project

```bash
cd testproject
```

### Step 4️⃣ : Run the Development Server

```bash
python manage.py runserver
```

**Output:**

```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

### Step 5️⃣ : View in Browser

Open your browser and visit:

```
http://127.0.0.1:8000/
```

You should see: **✅ The install worked successfully!**

---

## 🔹 Create a Django App

### Create an App

```bash
python manage.py startapp main
```

### Register App in `settings.py`

Open `testproject/settings.py` and find `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'main',  # Add this line
]
```

---

## 🔹 Explore Django Admin

### Create Superuser (Admin Account)

```bash
python manage.py migrate
python manage.py createsuperuser
```

Follow the prompts to set username, email, and password.

### Access Admin Panel

1. Run the server:

   ```bash
   python manage.py runserver
   ```

2. Visit:

   ```
   http://127.0.0.1:8000/admin/
   ```

3. Log in with your superuser credentials

---

## 🔹 Modify `settings.py`

### Change Time Zone

Open `testproject/settings.py` and find `TIME_ZONE`:

**Before:**

```python
TIME_ZONE = 'UTC'
```

**After (Example - Asia/Kathmandu):**

```python
TIME_ZONE = 'Asia/Kathmandu'
```

Other common timezones:

- `Asia/Dhaka` (Bangladesh)
- `Asia/Kolkata` (India)
- `America/New_York` (US Eastern)
- `Europe/London` (UK)

### Allow All Hosts (Development Only)

Find `ALLOWED_HOSTS`:

**Before:**

```python
ALLOWED_HOSTS = []
```

**After:**

```python
ALLOWED_HOSTS = ['*']  # Only for development!
```

### Add Templates Folder

Find `TEMPLATES`:

**Before:**

```python
TEMPLATES = [
    {
        'DIRS': [],
    }
]
```

**After:**

```python
TEMPLATES = [
    {
        'DIRS': [BASE_DIR / 'templates'],
    }
]
```

Then create the templates folder:

```bash
mkdir templates
```

---

## 🎯 Quick Summary

- **Django MVT**: Model (data) → View (logic) → Template (display)
- **URL Dispatcher**: Routes URLs to the correct view
- **View**: Processes requests and returns responses
- **Model**: Manages database operations
- **Template**: Renders HTML for the browser
- **Project vs App**: Project is the container, apps are features

---

## 📝 Common Commands Reference

| Command                            | Purpose                   |
| ---------------------------------- | ------------------------- |
| `django-admin startproject <name>` | Create new Django project |
| `python manage.py startapp <name>` | Create new Django app     |
| `python manage.py runserver`       | Start development server  |
| `python manage.py migrate`         | Apply database migrations |
| `python manage.py createsuperuser` | Create admin user         |
| `python manage.py shell`           | Django Python shell       |

---

## Task to be done:

- Create a **about** route:
```
urls.py -> views.py -> templates
```

- Explore admin through:
```bash
python manage.py runserver
```
```bash
http://127.0.0.1:8000/admin
```

- Create the username and password in terminal:

```bash
python manage.py migrate
```
```bash
python manage.py createsuperuser
```