from django.urls import path
from . import views

app_name = "hello"

# List of URL patterns for that can be accessed by the hello app
urlpatterns = [
    path("", views.index, name="index"),
    path("<str:name>", views.greet, name="greet"),
    
]