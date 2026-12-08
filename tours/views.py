from django.shortcuts import render, get_object_or_404
from destinations.models import Destination
from .models import Tour

def all_packages(request):
    destinations = Destination.objects.filter(active=True).order_by('-featured', 'name')
    tours = Tour.objects.filter(active=True, destination__active=True).select_related('destination', 'category').order_by('-featured', '-created_at')
    destination_slug = request.GET.get('destination', '').strip()
    selected_destination = None
    if destination_slug:
        selected_destination = get_object_or_404(destinations, slug=destination_slug)
        tours = tours.filter(destination=selected_destination)
    return render(request, "packages/all-packages.html", {
        "tours": tours,
        "destinations": destinations,
        "selected_destination": selected_destination,
    })

def detail(request, slug):
    return render(request, "packages/package-details.html", {
        "tour": get_object_or_404(Tour.objects.select_related('destination'), slug=slug, active=True, destination__active=True)
    })
