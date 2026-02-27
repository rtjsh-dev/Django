from django.db import models

# Create your models here.

class Category(models.Model):
    category = models.CharField(max_length=100)
    created_At = models.DateTimeField(auto_now_add=True)
    updated_At = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural= "Categories"

    def __str__(self):
        return self.category

class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    designation = models.CharField(max_length=100)
    photo = models.ImageField(default='images/image.png',upload_to="images")
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    