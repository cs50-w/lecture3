from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, "hello/index.html")

def henri(request):
    return HttpResponse("Hello, Henri")

def greet_old(request, name):
    return HttpResponse(f"Hello, {name.capitalize()}")

def greet(request, name):
    return render(request, "hello/greet.html", {
        "name": name.capitalize()
    })
