from django.urls import path
from . import views
urlpatterns=[path("",views.list,name="blog"),path("<slug:slug>/",views.detail,name="blog_detail")]
