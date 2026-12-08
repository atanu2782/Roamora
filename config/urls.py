from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from core import views as core_views
from core import legacy_views
from tours import views as tour_views
from blog import views as blog_views
from accounts import views as account_views
from bookings import views as booking_views

urlpatterns = [

# ==================================================
# DJANGO ADMIN
# ==================================================

path('admin/', admin.site.urls),


# ==================================================
# LEGACY FRONTEND URLs
# These routes preserve the original HTML structure.
# ==================================================

# Home
path(
    'index.html',
    core_views.home,
    name='legacy_home'
),


# Main Pages
path(
    'contact.html',
    core_views.contact,
    name='legacy_contact'
),

path(
    'custom-trip.html',
    core_views.custom_trip,
    name='legacy_custom_trip'
),


# ==================================================
# PACKAGES
# ==================================================

path(
    'packages/all-packages.html',
    tour_views.all_packages,
    name='legacy_all_packages'
),

path(
    'packages/gangtok.html',
    legacy_views.legacy_gangtok,
    name='legacy_gangtok'
),

path(
    'packages/darjeeling.html',
    legacy_views.legacy_darjeeling,
    name='legacy_darjeeling'
),

path(
    'packages/package-details.html',
    legacy_views.legacy_package_detail,
    name='legacy_package_detail'
),

# IMPORTANT:
# Supports the URL currently causing your 404 error.
path(
    'tours/package-details.html',
    legacy_views.legacy_package_detail,
    name='legacy_tours_package_detail'
),


# ==================================================
# BLOG
# ==================================================

path(
    'blog/blog.html',
    blog_views.list,
    name='legacy_blog'
),

path(
    'blog/blog-details.html',
    legacy_views.legacy_blog_detail,
    name='legacy_blog_detail'
),


# ==================================================
# AUTHENTICATION
# ==================================================

path(
    'auth/login.html',
    account_views.login_view,
    name='legacy_login'
),

path(
    'auth/register.html',
    account_views.register,
    name='legacy_register'
),


# ==================================================
# USER PAGES
# ==================================================

path(
    'user/dashboard.html',
    account_views.dashboard,
    name='legacy_dashboard'
),

path(
    'user/profile.html',
    account_views.profile,
    name='legacy_profile'
),

path(
    'user/bookings.html',
    booking_views.my_bookings,
    name='legacy_bookings'
),

path(
    'user/favourites.html',
    account_views.favourites,
    name='legacy_favourites'
),


# ==================================================
# BOOKING
# ==================================================

path(
    'booking/booking.html',
    booking_views.booking,
    name='legacy_booking'
),


# ==================================================
# CANONICAL DJANGO URLs
# ==================================================

path(
    '',
    include('core.urls')
),

path(
    'accounts/',
    include('accounts.urls')
),

path(
    'tours/',
    include('tours.urls')
),

path(
    'blog/',
    include('blog.urls')
),

path(
    'booking/',
    include('bookings.urls')
),

path(
    'enquiries/',
    include('enquiries.urls')
),


]

# ==================================================

# MEDIA FILES

# ==================================================

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
)
