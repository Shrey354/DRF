from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def api_view(request):
    return JsonResponse({'message':'hello world'})
