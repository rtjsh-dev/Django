# 🚀 Session 4: Django Features

## 📚 Topics Covered
- **Models**: Structuring the database
- **Migration**: Applying changes we make in the project to the actual database.
- **Media file configuration**: How we can manage the media files in Django

## Model

A Model in Django is a Python class that defines the structure of a database table.

Model = Blueprint of a database table

Basic example:

```python
from django.db import models

class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
```
### What is Model exactly?
Model is a base class provided by Django.
It gives your class:
- Database table behavior
- ORM functionality
- Query methods (.objects.all(), .create())

- Migration support

### Create and apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```
### MIGRATION:
- A way of applying changes that we make in our project to the actual database.
- The changes are made in **models.py** file in our project and those changes are updated to the actual database through migration

Think of it like:
```bash
    Models = Blueprint (design)
    Database = Real Building
    Migration = The process of building or updating the building based on the blueprint
```

In order to see the database created, we need to register the model in **admin.py**.
```bash
admin.site.register(model_name)
```

To show the created object in tabular form:
```bash
from django.contrib import admin
from .models import Employee

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'age', 'email')  # show these columns

admin.site.register(Employee, EmployeeAdmin)
```
Django creates a table like:
```bash
Database Table: Employee
id	first_name	last_name   age	  email
```

- Django automatically adds `id` as the primary key.

What happens here:

- `class Employee(models.Model)` → Creates a table named `Student`
- `first_name = models.CharField()` → Creates a VARCHAR column
- `last_name = models.CharField()` → Creates a VARCHAR column
- `age = models.IntegerField()` → Creates an INTEGER column
- `email = models.EmailField()` → Creates an EMAIL column

Creating tables and fields is done inside `models.py`.

Common fields:

| Field Type    | Used For         |
| ------------- | ---------------- |
| `CharField`     | Short text       |
| `TextField`     | Long text        |
| `IntegerField`  | Numbers          |
| `FloatField`    | Decimal numbers  |
| `BooleanField`  | True/False       |
| `DateField`     | Date             |
| `DateTimeField` | Date and time    |
| `EmailField`    | Email validation |
| `FileField`     | File upload      |
| `ImageField`    | Image upload     |

Common Features(Arguments):
| Feature                       | Description                               |
| ----------------------------- | ----------------------------------------- |
| `max_length`                  | Maximum number of characters (required)   |
| `null=True`                   | Allows NULL in database                   |
| `blank=True`                  | Field can be empty in forms               |
| `default="value"`             | Default value                             |
| `unique=True`                 | No duplicate values allowed               |
| `db_index=True`               | Creates database index (faster searching) |
| `verbose_name="Student Name"` | Custom field name                         |
| `help_text="Enter full name"` | Help text in admin                        |
| `choices=CHOICES`             | Restrict values to fixed options          |

https://forms.gle/yC6AbGwcAQAhTMxy7
## Primary Key (PK)

Definition:

- A primary key is a column in a table that uniquely identifies each row.
- No two rows can have the same primary key, and it cannot be empty (NULL).
- Special model methods

## Foreign Key (FK)

Definition:

- A foreign key is a column in one table that refers to the primary key of another table.
- It is used to create relationships between tables.
---

## String representation method

`__str__()` method

Example:
```python
def __str__(self):
    return self.name
```

## Relationship examples

1. One-to-Many (`ForeignKey`)

One Course has many students.

Example models:

```python
class Course(models.Model):
    name = models.CharField(max_length=100)

class Student(models.Model):
    name = models.CharField(max_length=100)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
```
Django creates two tables.

1️⃣ course Table
```bash
id (PK)	name
1	    Math
2	    Science
3	    English
```
id is the primary key automatically created by Django.

2️⃣ student Table
```bash
id (PK)	name	course_id (FK)
1	    Ram	        1
2	    Sita	    1
3	    Hari	    2
``` 
course_id → foreign key pointing to course.id
In the DB, `course_id` is stored in the `Student` table. `on_delete=models.CASCADE` means deleting a course will delete its students.

2. Many-to-Many (`ManyToManyField`)

Students can study many subjects and subjects can have many students.

```python
class Student(models.Model):
    name = models.CharField(max_length=100)

class Subject(models.Model):
    name = models.CharField(max_length=100)
    students = models.ManyToManyField(Student)
```

Django creates a hidden connecting table to link both.
```bash
1️⃣ student Table
id	name
1	Ram
2	Sita
3	Hari
```
Each student is a row. id is automatically added as primary key.
```bash
2️⃣ subject Table
id	name
1	Math
2	Science
3	English
```
Each subject is a row. id is primary key.

3️⃣ Hidden Connecting Table (Many-to-Many Table)

Django automatically creates this table to link students and subjects.

By default, the table name is:
```bash
<appname>_subject_students
```

Example data:
```bash
id	subject_id	student_id
1	    1	            1
2	    1	            2
3	    2	            1
```
3. One-to-One (`OneToOneField`)

Each student has exactly one profile.

```python
class Student(models.Model):
    name = models.CharField(max_length=100)

class Profile(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    bio = models.TextField()
```

`OneToOne` behaves like a foreign key with a uniqueness constraint.

🔹 What Django Creates in the Database

Django will create two tables:

1️⃣ student Table
```bash
id	name
1	Ram
2	Sita
3	Hari
```
Each student gets a unique id (primary key).

2️⃣ profile Table
```bash
id	student_id	bio
1	1	Loves Maths
2	2	Science Fan
3	3	Football Player
```

Quick comparison:

| Relationship | Stored Where?                | Example           |
| ------------ | ---------------------------- | ----------------- |
| ForeignKey   | Child table stores parent ID | Student → Course  |
| ManyToMany   | Extra connecting table       | Student ↔ Subject |
| OneToOne     | Like ForeignKey but unique   | Student → Profile |

Meta class (extra model settings):

```bash
class Meta:
    ordering = ['name']
    verbose_name = "Student Record"
```

- `ordering = ['name']` auto-sorts queries like `Student.objects.all()` by name.
- `verbose_name` changes how the model appears in the admin.

Change table name:

```python
class Meta:
    db_table = "student_data"
```

This sets the DB table name instead of the default `appname_student`.

Final understanding in one line:
```bash
- `ForeignKey` → One-to-many (store parent ID)
- `ManyToManyField` → Many-to-many (creates extra table)
- `OneToOneField` → One-to-one (unique foreign key)
- `Meta` → Extra settings for the model
```

Example `models.py` (employee):

```python
class Employee(models.Model):
    first_name = models.CharField('First Name',max_length=100)
    last_name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='images')
    designation = models.CharField(max_length=100)
    email_address = models.EmailField(max_length=100, unique=True)
    phone_number = models.CharField(max_length=12, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    category = models.ForeignKey(Category, on_delete = models.CASCADE)
```
```bash
class Category(models.Model):
    category_name = models.CharField(max_length=100)
    created_At = models.DateTimeField(auto_now_add=True)
    updated_At = models.DateTimeField(auto_now=True)


    class Meta:
        verbose_name_plural = 'Categories'

     def __str__(self):
        return self.category_name
---
```

## MEDIA FILE CONFIGURATION:
- Media files are files that are uploaded by users while using the application.
```bash 
class Student(models.Model):
     photo = models.ImageField(upload_to='images', blank=True, null=True)
```
- There is a need of special configuration for the same.

### Create a media folder:

### In settings.py:
```bash
MEDIA_URL = '/media/' 
MEDIA_ROOT = BASE_DIR /'media'
```

### In urls.py:
```bash
from django.conf import settings
from django.conf.urls.static import static
urlpatterns= [---] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```