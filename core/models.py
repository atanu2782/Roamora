from django.db import models
class SiteSetting(models.Model):
 site_name=models.CharField(max_length=100,default="Roamora")
 email=models.EmailField(blank=True)
 phone=models.CharField(max_length=30,blank=True)
 whatsapp=models.CharField(max_length=30,blank=True)
 def __str__(self): return self.site_name
class Testimonial(models.Model):
 name=models.CharField(max_length=120)
 message=models.TextField()
 rating=models.PositiveSmallIntegerField(default=5)
 active=models.BooleanField(default=True)
 def __str__(self): return self.name
