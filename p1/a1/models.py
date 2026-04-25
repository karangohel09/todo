from django.db import models
class task(models.Model):
    task = models.CharField(max_length=300)
    completed  = models.BooleanField(default=False)
# Create your models here.
