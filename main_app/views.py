# from django.shortcuts import render
# main_app/views.py
from django.http import HttpResponse

def home(request):
    # This handles incoming requests and returns a response
    return HttpResponse("Hello, World! This is my first Django view.")