from django.db import models

# Create your models here.
class Author(models.Model):
    name=models.CharField(max_length=100)
    biography=models.TextField(blank=True)
    date_of_birth=models.DateField(null=True,blank=True)

    def __str__(self):
        return self.name