from django.db import models

# Create your models here.
class LoginInfo(models.Model):
    usertype = models.CharField(max_length=15) 
    username = models.CharField(max_length=100,unique=True) 
    password = models.CharField(max_length=256)

class Blog(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300)
    author = models.CharField(max_length=100)
    content = models.TextField()
    image = models.ImageField(upload_to="blog_images/",null=True, blank=True)
    published_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

