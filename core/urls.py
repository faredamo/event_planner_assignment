from django.urls import path
from . import views

urlpatterns = [
    path('get-all/', views.get_all_events),
    path('create/', views.create_event),
    path('get/<int:event_id>/', views.get_event),
]