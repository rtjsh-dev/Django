# 🚀 Session 5: Django Features

## 📚 Topics Covered
- **Fetching data from database**
- **Show data in table**: 
- **Designing the table**: 

# Fetching data from database

ORM -> Object Relational Mapping
- Django ORM is a technique that lets developers perform database operations using Python objects, without writing SQL. Think of it as a bridge between your code and the database. Instead of thinking in terms of tables and rows, you think in terms of classes and objects.

## How ORM works?
| Python (Object) | Database (Table) |
| --------------- | ---------------- |
| Model Class     | Table            |
| Model Object    | Row              |
| Model Field     | Column           |

### Example Without ORM (SQL)
```bash
SELECT * FROM employee;
```

### Same Example With Django ORM
```bash
Employee.objects.all()
```

### It offers following features:
- No SQL
- Pure Python
- Database-independent