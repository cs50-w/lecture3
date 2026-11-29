from django.urls import path
from . import views

app_name = "newyear"

# List of URL patterns for that can be accessed by the hello app
urlpatterns = [
    path("", views.index, name="index"),
    
    
]