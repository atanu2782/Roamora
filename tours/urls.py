from django.urls import path
from . import views
urlpatterns=[path("",views.all_packages,name="packages"),path("<slug:slug>/",views.detail,name="tour_detail")]
