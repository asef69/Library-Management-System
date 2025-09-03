from django.db import models
class Member(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    address = models.CharField(max_length=200, blank=True)
    membership_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    def __str__(self): return self.name
