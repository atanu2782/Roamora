from django.contrib import admin
from .models import TourCategory,Tour,ItineraryDay,TourImage
admin.site.register(TourCategory)
@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
 list_display=("title","destination","price","featured","active")
 list_filter=("active","featured","destination","category")
 search_fields=("title","destination__name")
 prepopulated_fields={"slug":("title",)}
admin.site.register(ItineraryDay)
admin.site.register(TourImage)
