from django.db import models
class BlogCategory(models.Model):
 name=models.CharField(max_length=100); slug=models.SlugField(unique=True)
 def __str__(self): return self.name
class BlogPost(models.Model):
 category=models.ForeignKey(BlogCategory,on_delete=models.SET_NULL,null=True,blank=True); title=models.CharField(max_length=250); slug=models.SlugField(unique=True); excerpt=models.TextField(blank=True); content=models.TextField(); image=models.ImageField(upload_to="blog/",blank=True,null=True); published=models.BooleanField(default=True); created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.title
