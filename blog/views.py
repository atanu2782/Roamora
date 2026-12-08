from django.shortcuts import render,get_object_or_404
from .models import BlogPost
def list(request): return render(request,"blog/blog.html",{"posts":BlogPost.objects.filter(published=True)})
def detail(request,slug): return render(request,"blog/blog-details.html",{"post":get_object_or_404(BlogPost,slug=slug,published=True)})
