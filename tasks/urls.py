from django.urls import path
from . import views

app_name = "tasks"

# List of URL patterns for that can be accessed by the hello app
urlpatterns = [
    path("", views.index, name="index"),
    path("add", views.add, name="add"),
    
    
]