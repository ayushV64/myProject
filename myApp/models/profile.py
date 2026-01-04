from django.db import models
from django.contrib.auth.models import User

class Person(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True)
    name = models.TextField(max_length=100)
    image = models.ImageField(upload_to='profile/', default='profiles/default.jpg')

    class Meta:
        abstract = True
