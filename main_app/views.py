# main_app/views.py
from django.shortcuts import render

def home(request):
    # This dictionary holds data you want to pass to your frontend HTML
    context = {
        'title': 'My First Django App',
        'view_count': 1
    }
    
    # Render takes the request, the template path, and the context data
    return render(request, 'main_app/index.html', context)
