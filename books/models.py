from django.db import models
from authors.models import Author
from categories.models import Category
# Create your models here.


class Book(models.Model):
    title=models.CharField(max_length=200)
    author=models.ForeignKey(Author,on_delete=models.CASCADE,related_name='books')
    isbn=models.CharField(max_length=13,unique=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='books')
    available=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)  
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
