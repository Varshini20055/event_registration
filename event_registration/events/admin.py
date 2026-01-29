from django.contrib import admin
from .models import Event, Participant, Registration

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'date', 'venue', 'max_participants', 'registered_count']
    list_filter = ['category', 'date']
    search_fields = ['title', 'venue']
    ordering = ['date']

@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    list_display = ['name', 'email']
    search_fields = ['name', 'email']
    ordering = ['name']

@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ['event', 'participant', 'registered_on']
    list_filter = ['event', 'registered_on']
    search_fields = ['event__title', 'participant__name', 'participant__email']
    ordering = ['-registered_on']