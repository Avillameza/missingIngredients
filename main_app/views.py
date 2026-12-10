from django.http import JsonResponse

def home_api(request):
    # This data will be consumed directly by React
    data = {
        'title': 'My Django + React App',
        'view_count': 1
    }
    return JsonResponse(data)