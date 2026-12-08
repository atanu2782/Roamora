from django.contrib import admin
from .models import Destination
@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
 list_display=("name","featured","active")
 list_filter=("featured","active")
 search_fields=("name","tagline")
 prepopulated_fields={"slug":("name",)}
