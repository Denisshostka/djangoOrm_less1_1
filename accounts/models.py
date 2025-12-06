from django.db import models

#модель "роль"
class role(models.Model):
    name = models.CharField(max_length=15)

class user(models.Model):
    name = models.CharField(max_length=15)
    email = models.EmailField()
    role = models.ForeignKey(role, on_delete=models.SET_NULL, null = True)