from django.db import models

# Create your models here.
class Events(models.Model):
    id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=55, null=True, blank=True)
    email=models.EmailField(null=True, blank=True)
    password=models.CharField(max_length=55)
    location=models.TextField(null=True, blank=True)
    date=models.DateField(null=True,blank=True)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    time=models.TimeField(null=True,blank=True)
    created_at = models.DateTimeField(null=True, blank=True)
    

    class meta:
        ordering:["created_at"]


