from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_create, name='event_create'), # This defines the URL
]
