# 🚀 Session 3: Django Exploration

## 📚 Topics Covered
- Bootstrap Integration in Django
- Loading Static Files
- Django Models (Database Basics)
- 

---

## 🎨 Bootstrap Integration

**Bootstrap** is one of the most popular CSS frameworks used to build **responsive** and **mobile-first** websites.

### Why Bootstrap?
- Provides ready-made CSS classes
- Saves development time
- Includes built-in components such as:
  - Forms
  - Tables
  - Navbars
  - Buttons
  - Modals

### Getting Started
Include **Bootstrap CDN (Content Delivery Network)** in your HTML file.

The CDN provides:
- **CSS** → layout & styling (`container`, `row`, `m-5`, etc.)
- **JavaScript** → interactive components (`Modal`, `Navbar toggle`, `Dropdown`)

🔗 Useful Links:
- https://getbootstrap.com/
- https://www.w3schools.com/

---

## 📂 Loading Static Files in Django

Websites usually require additional files such as:
- CSS
- JavaScript
- Images

In Django, these files are called **static files** and must be configured properly.

### Static Configuration (`settings.py`)

```python
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'static'
STATICFILES_DIRS = [
    'learningbasics/static'
]
```
## Meaning of Each Setting
Setting	Simple Meaning:
```bash
STATICFILES_DIRS	Where Django looks for static files (development time)
STATIC_ROOT	        Where Django gathers static files (production)
STATIC_URL	        URL path used in the browser
```
🧠 One-Line Memory Trick
```bash
Look → Pack → Serve

Look → STATICFILES_DIRS

Pack → STATIC_ROOT

Serve → STATIC_URL
```
### Template Tags for Static Files

Django uses template tags, which are different from plain HTML.

Example:
```bash
{% load static %}
<link rel="stylesheet" href="{% static 'css/style.css' %}">
```
## Django Models

Models are used to:

- Store data in the database

- Fetch data using logic

- Display data in the frontend

Django provides a default database configuration in settings.py.

### Creating Models

Models are created inside the app’s models.py file.

Example Model:
```bash
from django.db import models

class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='images')
    designation = models.CharField(max_length=100)
    email_address = models.EmailField(max_length=100, unique=True)
    phone_number = models.CharField(max_length=12, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```
### Task to Be Done
- Add a Static Image
- Folder Structure:
```bash
static/
 └── images/
     └── image_name.png
```
- Load Image in home.html:
```bash
{% load static %}
<img src="{% static 'images/image_name.png' %}" alt="">
```