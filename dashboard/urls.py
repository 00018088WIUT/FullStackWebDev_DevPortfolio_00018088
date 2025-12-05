from django.urls import path
from . import views

urlpatterns = [
    path('', views.admin_dashboard, name='admin_dashboard'),
    path('update/<int:booking_id>/<str:new_status>/', views.update_status, name='update_status'),
]