from django.contrib import admin
from .models import BlogCategory,BlogPost
admin.site.register(BlogCategory)
@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
 list_display=("title","category","published","created_at")
 list_filter=("published","category")
 search_fields=("title",)
 prepopulated_fields={"slug":("title",)}
