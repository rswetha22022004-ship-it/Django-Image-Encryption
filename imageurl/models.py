from django.db import models
import uuid

# Create your models here.
class ImageData(models.Model):
    employee_name = models.CharField(max_length=100, default="Unknown")
    image = models.FileField(upload_to='encrypted_images/')
    token = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    created_at=models.DateTimeField(auto_now_add=True)
    