from django.db import models

# Create your models here.
class Todo(models.Model):
    title = models.CharField(max_length=1000)
    complete = models.BooleanField(default=False)
    createdAt = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now_add=True)
    archive = models.BooleanField(default=False)

    def __str__(self):
        return self.title