from django.db import models

# Create your models here.
class Labour(models.Model):
    name=models.CharField(max_length=100)
    salary=models.IntegerField()
    department=models.CharField(max_length=100)
    pic=models.TextField()

    def __str__(self):
        return self.name
    