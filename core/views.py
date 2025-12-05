from django.shortcuts import render
from .models import MenuItem
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import MenuItemSerializer

def home(request):
    menu_items = MenuItem.objects.all()
    
    return render(request, 'core/home.html', {'menu_items': menu_items})


@api_view(['GET'])
def menu_api(request):
    items = MenuItem.objects.all()
    serializer = MenuItemSerializer(items, many=True)
    return Response(serializer.data)