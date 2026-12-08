from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import ensure_csrf_cookie

from .models import UserProfile


def _is_admin_user(user):
    return bool(user.is_authenticated and (user.is_staff or user.is_superuser))


def _admin_redirect_if_needed(request):
    if _is_admin_user(request.user):
        return redirect("/admin/")
    return None


def _safe_next_url(request):
    next_url = request.POST.get("next") or request.GET.get("next")
    if next_url and url_has_allowed_host_and_scheme(
        url=next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return next_url
    return None


def frontend_login_required(view_func):
    @login_required
    def wrapped(request, *args, **kwargs):
        if _is_admin_user(request.user):
            return redirect("/admin/")
        return view_func(request, *args, **kwargs)
    return wrapped


def _profile_for(user):
    profile, _ = UserProfile.objects.get_or_create(user=user)
    return profile


def _unique_username(base):
    base = (base or "user").strip()
    base = "".join(ch for ch in base if ch.isalnum() or ch in "._-") or "user"
    candidate = base[:150]
    counter = 1
    while User.objects.filter(username__iexact=candidate).exists():
        suffix = str(counter)
        candidate = f"{base[:150-len(suffix)-1]}-{suffix}"
        counter += 1
    return candidate


@never_cache
@ensure_csrf_cookie
def register(request):
    admin_redirect = _admin_redirect_if_needed(request)
    if admin_redirect:
        return admin_redirect
    if request.user.is_authenticated:
        return redirect("legacy_profile")

    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        phone = request.POST.get("phone", "").strip()

        if not full_name or not email or not password:
            messages.error(request, "Please fill in your name, email and password.")
            return redirect("legacy_register")

        if User.objects.filter(email__iexact=email).exists():
            messages.error(request, "An account with this email already exists. Please log in.")
            return redirect("legacy_login")

        if username and User.objects.filter(username__iexact=username).exists():
            messages.error(request, "That username is already in use. Please choose another one.")
            return redirect("legacy_register")

        if not username:
            username = _unique_username(email.split("@", 1)[0])

        parts = full_name.split()
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=parts[0] if parts else "",
                last_name=" ".join(parts[1:]) if len(parts) > 1 else "",
            )
        except IntegrityError:
            messages.error(request, "Unable to create the account. Please try again.")
            return redirect("legacy_register")

        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile.phone = phone
        profile.save()

        login(request, user)
        messages.success(request, "Your Roamora account was created successfully.")
        return redirect("legacy_profile")

    return render(request, "auth/register.html")


@never_cache
@ensure_csrf_cookie
def login_view(request):
    admin_redirect = _admin_redirect_if_needed(request)
    if admin_redirect:
        return admin_redirect

    if request.method == "POST":
        identifier = (
            request.POST.get("identifier")
            or request.POST.get("username")
            or request.POST.get("email")
            or ""
        ).strip()
        password = request.POST.get("password", "")

        user = None
        if identifier:
            user = authenticate(request, username=identifier, password=password)
            if user is None:
                try:
                    db_user = User.objects.get(email__iexact=identifier)
                    user = authenticate(
                        request, username=db_user.username, password=password
                    )
                except User.DoesNotExist:
                    pass

        if user is not None:
            # Keep Django Admin accounts separate from normal Roamora customer accounts.
            if user.is_staff or user.is_superuser:
                messages.error(request, "Admin accounts must sign in through the Django Admin panel.")
                return redirect("legacy_login")

            login(request, user)
            messages.success(request, f"Welcome back, {user.username}.")
            return redirect(_safe_next_url(request) or "legacy_profile")

        messages.error(request, "Invalid username/email or password.")

    elif request.user.is_authenticated:
        return redirect("legacy_profile")

    return render(request, "auth/login.html")


def logout_view(request):
    logout(request)
    messages.success(request, "You have been signed out.")
    return redirect("home")


@frontend_login_required
def dashboard(request):
    profile = _profile_for(request.user)
    from bookings.models import Booking, Favourite
    return render(request, "user/dashboard.html", {
        "profile": profile,
        "bookings_count": Booking.objects.filter(user=request.user).count(),
        "favourites_count": Favourite.objects.filter(user=request.user).count(),
    })


@never_cache
@ensure_csrf_cookie
@frontend_login_required
def profile(request):
    profile_obj = _profile_for(request.user)

    if request.method == "POST":
        request.user.first_name = request.POST.get("first_name", "").strip()
        request.user.last_name = request.POST.get("last_name", "").strip()
        email = request.POST.get("email", "").strip().lower()

        if email:
            duplicate = User.objects.exclude(pk=request.user.pk).filter(
                email__iexact=email
            ).exists()
            if duplicate:
                messages.error(request, "That email address is already used by another account.")
                return redirect("legacy_profile")
            request.user.email = email

        request.user.save()

        profile_obj.phone = request.POST.get("phone", "").strip()
        profile_obj.address = request.POST.get("address", "").strip()
        profile_obj.country = request.POST.get("country", "").strip()
        profile_obj.travel_style = request.POST.get("travel_style", "").strip()
        profile_obj.preferred_budget = request.POST.get("preferred_budget", "").strip()
        profile_obj.interests = ",".join(request.POST.getlist("interests"))

        # The account owner can upload or replace their own profile photo.
        avatar = request.FILES.get("avatar")
        if avatar:
            profile_obj.avatar = avatar

        profile_obj.save()
        messages.success(request, "Your profile was updated successfully.")
        return redirect("legacy_profile")

    initials = (
        (request.user.first_name[:1] or request.user.username[:1]).upper()
        + (request.user.last_name[:1]).upper()
    )
    return render(request, "user/profile.html", {
        "profile": profile_obj,
        "initials": initials,
        "selected_interests": [
            item for item in profile_obj.interests.split(",") if item
        ],
    })


@frontend_login_required
def favourites(request):
    from bookings.models import Favourite
    profile = _profile_for(request.user)
    return render(request, "user/favourites.html", {
        "profile": profile,
        "favourites": Favourite.objects.filter(user=request.user).select_related("tour"),
    })
