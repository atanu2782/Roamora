from django.db import models
class Destination(models.Model):
 name=models.CharField(max_length=120,unique=True)
 slug=models.SlugField(unique=True)
 tagline=models.CharField(max_length=200,blank=True)
 description=models.TextField(blank=True)
 image=models.ImageField(upload_to="destinations/",blank=True,null=True)
 featured=models.BooleanField(default=False)
 active=models.BooleanField(default=True)
 created_at=models.DateTimeField(auto_now_add=True)
 updated_at=models.DateTimeField(auto_now=True)
 class Meta: ordering=["name"]
 def __str__(self): return self.name
