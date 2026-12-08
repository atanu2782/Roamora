from django.contrib import admin
from .models import ContactMessage, CustomTripRequest


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "subject", "created_at", "resolved")
    list_filter = ("resolved", "created_at")
    search_fields = ("name", "email", "phone", "subject", "message")
    readonly_fields = ("created_at",)


@admin.register(CustomTripRequest)
class CustomTripRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "destination", "email", "phone", "travellers", "travel_date", "status", "created_at")
    list_filter = ("status", "travel_date", "created_at")
    search_fields = ("name", "destination", "email", "phone", "notes")
    readonly_fields = ("created_at",)
