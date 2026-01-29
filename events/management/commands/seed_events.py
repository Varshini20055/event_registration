from django.core.management.base import BaseCommand
from django.utils import timezone
from events.models import Event, Participant, Registration
import random
from datetime import timedelta

class Command(BaseCommand):
    help = 'Seed the database with sample events and participants'
    
    def handle(self, *args, **options):
        # Create events
        events_data = [
            {
                'title': 'Web Development Workshop',
                'category': 'workshop',
                'date': timezone.now() + timedelta(days=7),
                'venue': 'Tech Hub Main Hall',
                'max_participants': 30
            },
            {
                'title': 'Data Science Conference',
                'category': 'conference',
                'date': timezone.now() + timedelta(days=14),
                'venue': 'Convention Center',
                'max_participants': 100
            },
            {
                'title': 'AI Innovation Seminar',
                'category': 'seminar',
                'date': timezone.now() + timedelta(days=21),
                'venue': 'Innovation Lab',
                'max_participants': 50
            }
        ]
        
        events = []
        for event_data in events_data:
            event, created = Event.objects.get_or_create(**event_data)
            events.append(event)
            self.stdout.write(self.style.SUCCESS(f'{"Created" if created else "Found"} event: {event.title}'))
        
        # Create participants
        participants_data = [
            {'name': 'John Doe', 'email': 'john@example.com'},
            {'name': 'Jane Smith', 'email': 'jane@example.com'},
            {'name': 'Bob Johnson', 'email': 'bob@example.com'},
            {'name': 'Alice Brown', 'email': 'alice@example.com'},
            {'name': 'Charlie Wilson', 'email': 'charlie@example.com'},
        ]
        
        participants = []
        for participant_data in participants_data:
            participant, created = Participant.objects.get_or_create(**participant_data)
            participants.append(participant)
            self.stdout.write(self.style.SUCCESS(f'{"Created" if created else "Found"} participant: {participant.name}'))
        
       
        for event in events:
          
            num_registrations = random.randint(1, min(4, event.max_participants))
            for i in range(num_registrations):
                participant = participants[i]
                registration, created = Registration.objects.get_or_create(
                    event=event,
                    participant=participant
                )
                if created:
                    self.stdout.write(self.style.SUCCESS(f'Registered {participant.name} for {event.title}'))
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded the database!'))