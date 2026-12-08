from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import ensure_csrf_cookie

from tours.models import Tour
from .models import Booking


@never_cache
@ensure_csrf_cookie
@login_required
def booking(request):
    tours = Tour.objects.filter(active=True, destination__active=True).select_related("destination").order_by("title")
    requested_slug = (request.GET.get("tour") or request.POST.get("tour") or "").strip()
    selected_tour = None

    if requested_slug:
        selected_tour = get_object_or_404(tours, slug=requested_slug)

    if request.method == "POST":
        travel_date_value = request.POST.get("travel_date", "").strip()
        travellers_value = request.POST.get("travellers", "1").strip()
        contact_name = request.POST.get("full_name", "").strip()
        contact_email = request.POST.get("email", "").strip()
        special_request = request.POST.get("special_request", "").strip()

        if not selected_tour:
            messages.error(request, "Please select a travel package before continuing.")
        elif not travel_date_value:
            messages.error(request, "Please select your travel date.")
        else:
            try:
                travel_date = date.fromisoformat(travel_date_value)
                travellers = max(1, int(travellers_value))
            except (TypeError, ValueError):
                messages.error(request, "Please enter a valid travel date and number of travellers.")
            else:
                booking_obj = Booking.objects.create(
                    user=request.user,
                    tour=selected_tour,
                    travellers=travellers,
                    travel_date=travel_date,
                    contact_name=contact_name or request.user.get_full_name() or request.user.username,
                    contact_email=contact_email or request.user.email,
                    special_request=special_request,
                    total_amount=selected_tour.price * travellers,
                )
                messages.success(request, f"Your booking request for {selected_tour.title} has been created successfully.")
                return redirect("my_bookings")

    full_name = request.user.get_full_name() or request.user.username
    return render(request, "booking/booking.html", {
        "tours": tours,
        "selected_tour": selected_tour,
        "full_name": full_name,
        "email": request.user.email,
    })


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related("tour", "tour__destination").order_by("-created_at")
    return render(request, "user/bookings.html", {"bookings": bookings})
