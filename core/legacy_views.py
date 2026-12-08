from django.shortcuts import render
from tours.models import Tour
from blog.models import BlogPost


def legacy_package_detail(request):
    tour = Tour.objects.filter(active=True).first()
    return render(request, 'packages/package-details.html', {'tour': tour})


def legacy_gangtok(request):
    return render(request, 'packages/gangtok.html')


def legacy_darjeeling(request):
    return render(request, 'packages/darjeeling.html')


def legacy_blog_detail(request):
    post = BlogPost.objects.filter(published=True).first()
    return render(request, 'blog/blog-details.html', {'post': post})
