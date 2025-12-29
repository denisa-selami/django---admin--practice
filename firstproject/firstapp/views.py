from django.shortcuts import render
from django.http import HttpResponse
from django.views import View
from .models import MenuItem

def hello_world(request):
    return HttpResponse("hello_world")

def menu_view(request):
    items = MenuItem.objects.all()
    return render(request, "menu.html", {"items": items})


