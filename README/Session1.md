# Topics to be explored today:

**Session 1: Python Recap and Django Setup**

- Topics: Python basics (variables, functions, lists, dictionaries), virtual environments, installing Django.
- Hands-on: Install Python 3.10+, create a virtual environment, install Django, start a project.

## 🐍 What is Python?

Python is a programming language used to tell computers what to do.

```bash
Programmer
   │
   ▼
Source Code (High-Level Language e.g., Python, C, Java)
   │
   ▼
Compiler / Interpreter
   │
   ▼
Machine Code (Binary: 0s and 1s)
   │
   ▼
Computer Hardware (CPU executes it)
```

It is known for:

- Simple and readable syntax
- Beginner-friendly learning curve
- Large community and libraries

### Example Python Code

```python
print("Hello, World!")
```

## ✅ Uses of Python

Python is used in many areas:

- Web Development
- Data Science & Artificial Intelligence
- Automation (scripts & bots)
- Desktop Applications
- Game Development
- Cybersecurity

Learning Python opens many career opportunities.

## 🌐 What is Django?

Django is a web framework written in Python.

A framework is a collection of tools that helps you build websites faster without writing everything from scratch.

```bash
Python → Programming language
Django → Tool built using Python for web development
```

## 🚀 Why Use Django Instead of Plain Python?

Without Django, you must manually handle:

- Login systems
- Database connections
- Security
- URL routing

With Django, these features are already built in. Also it follows a "DRY" principle which means **"Don't Repeat Yourself."**

## 🔥 Key Features of Django

- User authentication (login & signup)
- Admin dashboard
- Database management
- Security protections
- URL routing
- Template system

## 📌 Example Django View

```python
def home(request):
   return HttpResponse("Hello Django")
```

Django automatically handles:

- Browser request
- Sending response
- URL mapping

You only write the logic. The **_ORM(Object Relational Mapping)_** of Django handles other thing on it's own.

### One-Line Summary

Browser request → User asks for a page  
URL mapping → Django decides which function to run  
Sending response → Django sends output back

## 🎯 Uses of Django

- Social media websites
- E-commerce sites
- Blogs
- School & college systems
- Portfolio websites
- REST APIs

Companies using Django:

- Instagram
- Pinterest
- Mozilla

## 💡 Why Python + Django is Great for Beginners

- Easy to learn
- Less code
- Fast development
- Clean structure
- Strong community support

You can build real projects quickly.

## 🛣️ Beginner Learning Path

- Learn Python basics
- Learn HTML & CSS
- Learn Django basics
- Build small projects
- Add database & authentication

## 🎓 Career Benefits

- High demand skills
- Good salary potential
- Works in startups & large companies
- Can move to backend, full-stack, or AI later

## ✅ Summary

Python gives you the ability to program.
Django gives you the ability to build real-world web applications.

Start small, practice daily, and build projects.

## Python installation

Visit: https://www.python.org/downloads/release/python-3120/

# Python Basics

## 1. Functions

## Overview

A function is a reusable block of code that performs a specific task. Functions help organize code, reduce repetition, and make programs easier to maintain.

## Parts of a Function

### 1. Function Definition

The function definition is where you create and name your function using the `def` keyword.

```python
def function_name():
    # code block
    return
```

Parameters are variables listed inside the parentheses in the function definition. They act as placeholders for values the function will receive.

```python
def greet(name, age):  # 'name' and 'age' are parameters
    print(f"Hello {name}, you are {age} years old")
```

### 3. Function Call

A function call is when you execute the function by using its name followed by parentheses.

```python
greet("Alice", 25)  # This calls the function
```

### 4. Arguments

Arguments are the actual values you pass to the function when calling it. They fill in the parameters.

```python
greet("Alice", 25)  # "Alice" and 25 are arguments
```

### Example

```python
def greet(name, age):
    return f"Hello {name}, you are {age} years old."

message = greet("Alice", 25)
print(message)
```

Types of arguments:

- Positional arguments → matched to parameters by position
- Keyword arguments → matched to parameters by name
- Default arguments → parameters with default values

### Complete Example: Combining All Parts

```python
def calculate_total_price(item_name, price, quantity=1, tax_rate=0.08):
    subtotal = price * quantity
    tax = subtotal * tax_rate
    total = subtotal + tax

    print(f"Item: {item_name}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Total: ${total:.2f}")
    print("-" * 30)

    return total


# FUNCTION CALLS with ARGUMENTS

# Call 1: Using positional arguments
calculate_total_price("Laptop", 999.99, 2)

# Call 2: Using keyword arguments
calculate_total_price(item_name="Mouse", price=29.99, quantity=3, tax_rate=0.10)

# Call 3: Mix of positional and keyword arguments
calculate_total_price("Keyboard", 79.99, tax_rate=0.05)

# Call 4: Using default parameter values
result = calculate_total_price("USB Cable", 12.99)
print(f"Returned value: ${result:.2f}")
```

---

## Key Takeaways

1. **Function Definition** = Creating the function with `def`
2. **Parameters** = Variables in the function definition (placeholders)
3. **Arguments** = Actual values passed when calling the function
4. **Function Call** = Executing the function with `function_name(arguments)`
5. **Return Value** = What the function gives back (optional)

## Practice Exercise

Try creating your own function that calculates the perimeter of a square.

<details>
<summary>Solution</summary>

```python
def perimeter(length):
    return f"Perimeter of square is {4 * length}"

print(perimeter(5))
```

</details>

## 2. Loops

Python has loops that allow you to execute a block of code repeatedly. The main types are `for` and `while` loops. We also have nested loops and loop control statements.

---

### 1. for Loop

**Definition:** A `for` loop is used to iterate over a sequence (list, tuple, string, or range) and execute code for each item.

### Syntax

```python
for variable in sequence:
    # code to execute
```

### Example 1: Looping through a list

```python
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
```

### Example 2: Looping using range()

```python
for i in range(1, 6):
    print(i)
```

---

### 2. while Loop

**Definition:** A `while` loop runs a block of code as long as a condition is True.

### Syntax

```python
while condition:
    # code to execute
```

### Example 1: Counting

```python
i = 1
while i <= 5:
    print(i)
    i += 1
```

### Example 2: User input

```python
password = ""
while password != "python123":
    password = input("Enter password: ")
print("Access granted")
```

---

### 3. Nested Loops

**Definition:** A nested loop is a loop inside another loop.

### Example

```python
for i in range(1, 4):
    for j in range(1, 3):
        print(f"i={i}, j={j}")
```

---

### 4. Loop Control Statements

Python provides keywords to control loop behavior:

| Keyword  | Purpose                                 |
| -------- | --------------------------------------- |
| break    | Exit the loop immediately               |
| continue | Skip the current iteration and continue |
| pass     | Do nothing (placeholder)                |

### Example: break

```python
for i in range(1, 6):
    if i == 3:
        break
    print(i)
```

### Example: continue

```python
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
```

---

### Summary Table

| Loop Type | Use Case                       | Example                                          |
| --------- | ------------------------------ | ------------------------------------------------ |
| for       | Iterate over sequence          | for i in range(5): print(i)                      |
| while     | Repeat while condition is True | while i<5: print(i)                              |
| Nested    | Loop inside another loop       | for i in range(3): for j in range(2): print(i,j) |
| break     | Exit loop                      | Stops immediately                                |
| continue  | Skip iteration                 | Skips current iteration                          |

---

Loops are used to repeat a block of code multiple times.

## 3. Lists

### Definition

A **list** is an ordered, mutable collection of items.

### Example

```python
numbers = [1, 2, 3, 4]
numbers.append(5)
print(numbers)
```

### Accessing Elements

```python
print(numbers[0])  # first element
```

---

## 4. Dictionaries

### Definition

A **dictionary** stores data in key-value pairs.

### Example

```python
student = {
    "name": "Rajesh",
    "age": 22,
    "course": "Computer Engineering"
}

print(student["name"])
```

---

## 5. List Comprehension

### Definition

List comprehension is a **short and clean way** to create lists using a single line.

### Syntax

```python
new_list = [expression for item in iterable if condition]
```

### Example

```python
squares = [x*x for x in range(1, 6)]
print(squares)
```

---

## 6. Dictionary Comprehension

### Definition

Dictionary comprehension creates dictionaries in a concise way.

### Syntax

```python
new_dict = {key: value for item in iterable}
```

### Example

```python
square_dict = {x: x*x for x in range(1, 6)}
print(square_dict)
```

---

# Object-Oriented Programming (OOP) in Python

**Object-Oriented Programming (OOP)** is a way of writing code that organizes your program around **objects** - things that have characteristics (data) and can do actions (functions).

Example: In real life, a **car** has properties (color, brand, speed) and can perform actions (start, stop, accelerate). OOP lets us represent real-world things in code!

In OOP, real-world entities are represented as objects. Each object contains:

- **Attributes (properties)** – describes the object
- **Methods (functions)** – defines the behavior of the object

## Class and Object

### Class

A class is a blueprint or template used to create objects.

### Object

An object is an instance of a class.

### Example

```python
class Student:
    def greet(self):
        print("Hello, I am a student")

s1 = Student()
s1.greet()
```

### Explanation

- `class Student:` defines a class
- `s1 = Student()` creates an object
- `s1.greet()` calls the method


### Another Example:

```python
class Student:
    def __init__(self, name, age):
        self.name = name      # Attribute
        self.age = age        # Attribute

    def study(self):
        print(self.name, "is studying")   # Behaviour

    def introduce(self):
        print("My name is", self.name, "and I am", self.age, "years old")  # Behaviour


# Creating an object
s1 = Student("Rajesh", 20)

# Accessing attributes
print(s1.name)
print(s1.age)

# Calling behaviours
s1.study()
s1.introduce()
```
**What is `self`?**
- `self` refers to the object itself
- It's like saying "this dog" or "this car"
- You must include it as the first parameter in methods
- `self` is used to access and modify the object’s attributes, whereas parameters only hold temporary values.

**What is `__init__`?**
- It's a special method called a **constructor**
- It runs automatically when you create a new object
- It sets up the initial attributes

## Four Main OOP Concepts

### 1. Encapsulation

Encapsulation means binding data and methods together inside a class.

```python
class Account:
    def __init__(self, balance):
        self.balance = balance

    def show_balance(self):
        print("Balance:", self.balance)

acc = Account(1000)
acc.show_balance()
```

### 2. Inheritance

Inheritance allows a class to acquire properties and methods from another class.

```python
class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):
    pass

german_shephard = Dog()
huskey = Dog()
d.sound()
```

### 3. Polymorphism

Polymorphism means using the same method name with different behaviors.

```python
class Cat:
    def sound(self):
        print("Meow")

class Dog:
    def sound(self):
        print("Bark")

c = Cat()
d = Dog()

c.sound()
d.sound()
```

### 4. Abstraction

Abstraction hides complex implementation details and shows only essential features.

```python
class Car:
    def start(self):
        # 100 lines of code to actually start a car 
        print("Car started")

c = Car()
c.start()
```

## Importance of OOP

- Improves code organization
- Encourages reusability
- Simplifies maintenance
- Widely used in real-world software development

## Summary

- **Class** → Blueprint
- **Object** → Instance of class
- **Encapsulation** → Data hiding and binding
- **Inheritance** → Code reuse
- **Polymorphism** → Same interface, different behavior
- **Abstraction** → Hide complexity

## Installation of git-bash:
```bash
git-scm.com
```

----------------------------------------------------------------


# 🐍 Python Virtual Environment (venv)
## Complete Setup Guide & Best Practices

## 📌 What is a Virtual Environment?

A **virtual environment** is an isolated Python workspace that allows you to install and manage project-specific packages without affecting other projects or the system Python installation.

### 🎯 Each project can have its own:

- ✨ Python interpreter
- 📦 Libraries and dependencies
- 🔢 Package versions
- ⚙️ Configuration settings

## 🤔 Why is Virtual Environment Needed?

### 1️⃣ **Prevents Dependency Conflicts**

Different projects may need different versions of the same package.

**Example:**

| Project   | Django Version |
| --------- | -------------- |
| Project A | Django 3.2     |
| Project B | Django 5.0     |

Virtual environments allow both to exist separately without conflicts! 🎉

---

### 2️⃣ **Keeps System Python Safe**

Installing many packages globally can:

- 🚫 Break system tools
- 💥 Cause version conflicts
- 🔧 Corrupt system dependencies

Virtual environments protect your system Python installation.

---

### 3️⃣ **Makes Projects Portable**

Using a `requirements.txt` file, anyone can recreate the exact same environment:

- 🌍 Share projects easily
- 🔄 Deploy consistently
- 👥 Collaborate seamlessly

---

### 4️⃣ **Industry Best Practice**

All professional Python and Django projects use virtual environments:

- ✅ Required by most companies
- ✅ Expected in open-source projects
- ✅ Essential for DevOps workflows

---

## 🧱 How Virtual Environment Works

Each project contains its own isolated environment:

```
myproject/
├── venv/                    # Virtual environment folder
│   ├── Scripts/             # (Windows) Activation scripts & executables
│   ├── bin/                 # (Mac/Linux) Activation scripts & executables
│   ├── Lib/                 # Installed packages
│   └── pyvenv.cfg           # Configuration file
├── app.py                   # Your application code
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

## ⚙️ Step-by-Step Setup

### ✅ **Step 1: Open Terminal / Command Prompt**

**Windows:**

```
Win + R → Type "cmd" → Enter
```

**Or use:**

- PowerShell
- Git Bash
- Windows Terminal

---

### ✅ **Step 2: Navigate to Your Project Folder**

**Create new project:**

```bash
mkdir myproject
cd myproject
```

**Or navigate to existing project:**

```bash
cd path/to/your/project
```

---

### ✅ **Step 3: Create Virtual Environment**

```bash
python -m venv venv
```

**Alternative name (optional):**

```bash
python -m venv env
python -m venv .venv
```

> 💡 **Tip:** A folder named `venv` will be created containing all virtual environment files.

---

### ✅ **Step 4: Activate Virtual Environment**

#### **Windows (CMD):**

```cmd
venv\Scripts\activate
```

#### **Windows (PowerShell):**

```powershell
venv\Scripts\Activate.ps1
```

#### **Windows (Git Bash):**

```bash
source venv/Scripts/activate
```

#### **Mac/Linux:**

```bash
source venv/bin/activate
```

**Success indicator:**

```
(venv) C:\Users\YourName\myproject>
```

You should see `(venv)` prefix in your terminal prompt! 🎊

---

### ✅ **Step 5: Upgrade pip (Recommended)**

```bash
python -m pip install --upgrade pip
```

This ensures you have the latest package installer.

---

### ✅ **Step 6: Install Packages**

**Install Django:**

```bash
pip install django
```

**Install multiple packages:**

```bash
pip install django djangorestframework pillow
```

**Install specific version:**

```bash
pip install django==5.0
```

---

### ✅ **Step 7: Verify Installation**

**Check installed packages:**

```bash
pip list
```

**Check specific package:**

```bash
pip show django
```

---

## 🛠️ Essential Commands Reference

| Command                                   | Description                    |
| ----------------------------------------- | ------------------------------ |
| `python -m venv venv`                     | Create virtual environment     |
| `venv\Scripts\activate` (Windows CMD)     | Activate environment           |
| `source venv/Scripts/activate` (Git Bash) | Activate environment           |
| `source venv/bin/activate` (Mac/Linux)    | Activate environment           |
| `deactivate`                              | Deactivate environment         |
| `pip install package_name`                | Install a package              |
| `pip uninstall package_name`              | Remove a package               |
| `pip list`                                | List all installed packages    |
| `pip freeze > requirements.txt`           | Save dependencies              |
| `pip install -r requirements.txt`         | Install from requirements file |
| `python --version`                        | Check Python version           |
| `which python` (Mac/Linux)                | Show Python path               |
| `where python` (Windows)                  | Show Python path               |

---

## 💾 Managing Dependencies

### **Save Dependencies**

```bash
pip freeze > requirements.txt
```

This creates a file listing all installed packages with versions:

```
Django==5.0.1
djangorestframework==3.14.0
Pillow==10.1.0
```

### **Install from Requirements File**

```bash
pip install -r requirements.txt
```

Perfect for:

- 🚀 Deploying to production
- 👥 Sharing with team members
- 🔄 Setting up on new machines

---

## 🚫 Deactivating Virtual Environment

When you're done working:

```bash
deactivate
```

Your terminal will return to normal:

```
C:\Users\YourName\myproject>
```

---

## 🎯 Best Practices

### ✅ **DO:**

- ✔️ Create a new venv for each project
- ✔️ Add `venv/` to `.gitignore`
- ✔️ Keep `requirements.txt` updated
- ✔️ Use descriptive package versions
- ✔️ Activate venv before installing packages

### ❌ **DON'T:**

- ✖️ Commit `venv/` folder to Git
- ✖️ Install packages globally
- ✖️ Share venv folders between projects
- ✖️ Forget to activate before installing

---

## 🐛 Common Issues & Solutions

### **Issue 1: "python is not recognized"**

**Solution:** Add Python to PATH during installation or reinstall Python.

### **Issue 2: PowerShell script execution error**

```
venv\Scripts\Activate.ps1 cannot be loaded
```

**Solution:**

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### **Issue 3: Wrong Python version**

**Solution:** Specify Python version explicitly:

```bash
python3.11 -m venv venv
```

### **Issue 4: pip is outdated**

**Solution:**

```bash
python -m pip install --upgrade pip
```

---

## 📝 .gitignore Template

Always add this to your `.gitignore`:

```gitignore
# Virtual Environment
venv/
env/
.venv/
ENV/

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Django
*.log
db.sqlite3
media/
staticfiles/

# IDE
.vscode/
.idea/
*.swp
```

---

## 🎓 Quick Start Checklist

- [ ] Create project folder
- [ ] Navigate to project in terminal
- [ ] Create virtual environment: `python -m venv venv`
- [ ] Activate virtual environment
- [ ] Upgrade pip: `python -m pip install --upgrade pip`
- [ ] Install required packages
- [ ] Create `requirements.txt`
- [ ] Add `venv/` to `.gitignore`
- [ ] Start coding! 🚀

---

## 📚 Additional Resources

- [Official Python venv Documentation](https://docs.python.org/3/library/venv.html)
- [Django Documentation](https://docs.djangoproject.com/)
- [pip Documentation](https://pip.pypa.io/en/stable/)
