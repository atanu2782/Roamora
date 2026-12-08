from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import ensure_csrf_cookie

from .models import ContactMessage, CustomTripRequest


@never_cache
@ensure_csrf_cookie
@require_http_methods(["GET", "POST"])
def contact_enquiry(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        phone = request.POST.get("phone", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if not name or not email or not message:
            messages.error(request, "Please enter your name, email and message.")
            return render(request, "contact.html", status=400)

        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message,
        )
        messages.success(request, "Thank you! Your enquiry has been sent successfully.")
        return redirect("legacy_contact")

    return render(request, "contact.html")


@never_cache
@ensure_csrf_cookie
@require_http_methods(["GET", "POST"])
def custom_trip_enquiry(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip().lower()
        phone = request.POST.get("phone", "").strip()
        destination = request.POST.get("destination", "").strip()
        travellers_raw = request.POST.get("travellers", "1").strip()
        travel_date = request.POST.get("travel_date") or None
        budget = request.POST.get("budget", "").strip()
        notes = request.POST.get("notes", "").strip()

        try:
            travellers = max(1, int(travellers_raw or 1))
        except ValueError:
            travellers = 1

        if not name or not email or not phone or not destination:
            messages.error(request, "Please complete your name, email, phone and destination.")
            return render(request, "custom-trip.html", status=400)

        CustomTripRequest.objects.create(
            name=name,
            email=email,
            phone=phone,
            destination=destination,
            travellers=travellers,
            travel_date=travel_date,
            budget=budget,
            notes=notes,
        )
        messages.success(request, "Your custom trip enquiry has been sent successfully.")
        return redirect("legacy_custom_trip")

    return render(request, "custom-trip.html")
