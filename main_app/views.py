# main_app/views.py
from django.http import JsonResponse
from .models import ApplicationLog

def home_api(request):
    # Fetch, create, or modify records dynamically using the active PostgreSQL ORM layer
    log_record, created = ApplicationLog.objects.get_or_create(
        id=1, 
        defaults={'title': 'My Live Django + React App', 'view_count': 0}
    )
    
    # Increment the view count tracking variable on every endpoint request load
    log_record.view_count += 1
    log_record.save()
    
    data = {
        'title': log_record.title,
        'view_count': log_record.view_count,
        'timestamp': log_record.created_at.isoformat()
    }
    return JsonResponse(data)
