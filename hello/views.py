from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def index(request):
    return HttpResponse("Hello, word2")

def henri(request):
    return HttpResponse("Hello, Henri")
