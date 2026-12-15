from django.shortcuts import render
from .models import FoodStore


def index(request):
    stores = FoodStore.objects.all()
    return render(request, 'index.html', {'stores': stores})