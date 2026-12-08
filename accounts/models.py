from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    phone = models.CharField(max_length=30, blank=True)
    address = models.TextField(blank=True)
    country = models.CharField(max_length=100, blank=True)
    travel_style = models.CharField(max_length=50, blank=True)
    preferred_budget = models.CharField(max_length=50, blank=True)
    interests = models.CharField(max_length=300, blank=True)
    avatar = models.ImageField(upload_to="profiles/", blank=True, null=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.email or self.user.username
