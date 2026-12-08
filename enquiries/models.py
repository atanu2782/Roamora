from django.db import models
class ContactMessage(models.Model):
 name=models.CharField(max_length=120); email=models.EmailField(); phone=models.CharField(max_length=30,blank=True); subject=models.CharField(max_length=200,blank=True); message=models.TextField(); created_at=models.DateTimeField(auto_now_add=True); resolved=models.BooleanField(default=False)
 def __str__(self): return self.name
class CustomTripRequest(models.Model):
 name=models.CharField(max_length=120); email=models.EmailField(); phone=models.CharField(max_length=30); destination=models.CharField(max_length=150); travellers=models.PositiveIntegerField(default=1); travel_date=models.DateField(null=True,blank=True); budget=models.CharField(max_length=100,blank=True); notes=models.TextField(blank=True); created_at=models.DateTimeField(auto_now_add=True); status=models.CharField(max_length=30,default="new")
 def __str__(self): return f"{self.name} - {self.destination}"
