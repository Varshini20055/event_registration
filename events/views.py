from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.db.models import Q
import csv

from .models import Event, Participant, Registration
from .forms import RegistrationForm

def event_list(request):
    events = Event.objects.all().order_by('date')
    return render(request, 'events/event_list.html', {'events': events})

def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    
    if request.method == 'POST':
        if event.is_full:
            messages.error(request, "This event is already full. Registration is closed.")
            return redirect('event_detail', event_id=event_id)
        
        form = RegistrationForm(request.POST, event=event)
        if form.is_valid():
            form.save()
            messages.success(request, "You have successfully registered for this event!")
            return redirect('event_detail', event_id=event_id)
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = RegistrationForm(event=event)
    
    return render(request, 'events/event_detail.html', {
        'event': event,
        'form': form,
        'available_spots': event.max_participants - event.registered_count
    })

def organizer_dashboard(request):
    events = Event.objects.all().order_by('-date')
    return render(request, 'events/organizer_dashboard.html', {'events': events})

def event_participants(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    participants = Registration.objects.filter(event=event).select_related('participant')
    
    # Search functionality
    search_query = request.GET.get('q')
    if search_query:
        participants = participants.filter(
            Q(participant__name__icontains=search_query) |
            Q(participant__email__icontains=search_query)
        )     
    
    # Export functionality
    export_format = request.GET.get('export')
    if export_format == 'csv':
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = f'attachment; filename="{event.title}_participants.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Name', 'Email', 'Registered On'])
        
        for registration in participants:
            writer.writerow([
                registration.participant.name,
                registration.participant.email,
                registration.registered_on.strftime('%Y-%m-%d %H:%M')
            ])
        
        return response
    
    return render(request, 'events/event_participants.html', {
        'event': event,
        'participants': participants,
        'search_query': search_query or ''
    })

def participant_events(request, email):
    participant = get_object_or_404(Participant, email=email)
    registrations = Registration.objects.filter(participant=participant).select_related('event')
    
    return render(request, 'events/participant_events.html', {
        'participant': participant,
        'registrations': registrations
    })

def cancel_registration(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)
    
    if not registration.can_cancel:
        messages.error(request, "Cancellation is not allowed at this time. The cutoff date has passed.")
        return redirect('participant_events', email=registration.participant.email)
    
    if request.method == 'POST':
        participant_email = registration.participant.email
        registration.delete()
        messages.success(request, "Your registration has been successfully cancelled.")
        return redirect('participant_events', email=participant_email)
    
    return render(request, 'events/cancel_registration.html', {'registration': registration})