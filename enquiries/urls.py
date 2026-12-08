from django.urls import path
from . import views

urlpatterns = [
    path("contact/", views.contact_enquiry, name="contact_enquiry"),
    path("custom-trip/", views.custom_trip_enquiry, name="custom_trip_enquiry"),
]
