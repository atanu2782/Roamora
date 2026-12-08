from django.db import models
from destinations.models import Destination
class TourCategory(models.Model):
 name=models.CharField(max_length=100); slug=models.SlugField(unique=True)
 def __str__(self): return self.name
class Tour(models.Model):
 destination=models.ForeignKey(Destination,on_delete=models.CASCADE,related_name="tours")
 category=models.ForeignKey(TourCategory,on_delete=models.SET_NULL,null=True,blank=True,related_name="tours")
 title=models.CharField(max_length=200); slug=models.SlugField(unique=True); short_description=models.CharField(max_length=300,blank=True); description=models.TextField(blank=True); nights=models.PositiveIntegerField(default=3); price=models.DecimalField(max_digits=10,decimal_places=2); image=models.ImageField(upload_to="tours/",blank=True,null=True); featured=models.BooleanField(default=False); active=models.BooleanField(default=True); created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
 def __str__(self): return self.title
class ItineraryDay(models.Model):
 tour=models.ForeignKey(Tour,on_delete=models.CASCADE,related_name="itinerary"); day_number=models.PositiveIntegerField(); title=models.CharField(max_length=200); description=models.TextField()
 class Meta: ordering=["day_number"]
 def __str__(self): return f"{self.tour} - Day {self.day_number}"
class TourImage(models.Model):
 tour=models.ForeignKey(Tour,on_delete=models.CASCADE,related_name="images"); image=models.ImageField(upload_to="tours/gallery/"); caption=models.CharField(max_length=150,blank=True)
 def __str__(self): return f"{self.tour} image"
