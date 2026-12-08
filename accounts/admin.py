from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

from .models import UserProfile


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    extra = 0
    fields = (
        "phone", "address", "country", "travel_style",
        "preferred_budget", "interests",
    )


if UserProfileInline not in UserAdmin.inlines:
    UserAdmin.inlines = tuple(UserAdmin.inlines) + (UserProfileInline,)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "full_name", "phone", "country", "travel_style")
    search_fields = (
        "user__username", "user__email", "user__first_name",
        "user__last_name", "phone", "country",
    )
    list_filter = ("country", "travel_style")
    list_select_related = ("user",)
    exclude = ("avatar",)

    @admin.display(description="Full name")
    def full_name(self, obj):
        return obj.user.get_full_name()
