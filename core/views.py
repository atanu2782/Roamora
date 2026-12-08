from django.shortcuts import render
from destinations.models import Destination
from tours.models import Tour
from .models import Testimonial
from enquiries.views import contact_enquiry, custom_trip_enquiry

def home(request):
    destinations = Destination.objects.filter(active=True).order_by('-featured', 'name')[:12]
    tours = Tour.objects.filter(active=True, destination__active=True).order_by('-featured', '-created_at')[:6]
    return render(request, "index.html", {
        "destinations": destinations,
        "tours": tours,
        "testimonials": Testimonial.objects.filter(active=True),
    })

def contact(request):
    return contact_enquiry(request)

def custom_trip(request):
    return custom_trip_enquiry(request)
