from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('event/<int:event_id>/', views.event_detail, name='event_detail'),
    path('organizer/dashboard/', views.organizer_dashboard, name='organizer_dashboard'),
    path('organizer/event/<int:event_id>/participants/', views.event_participants, name='event_participants'),
    path('participant/<str:email>/events/', views.participant_events, name='participant_events'),
    path('registration/<int:registration_id>/cancel/', views.cancel_registration, name='cancel_registration'),
]