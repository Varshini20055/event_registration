from django import forms
from .models import Participant, Registration

class RegistrationForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    
    def __init__(self, *args, **kwargs):
        self.event = kwargs.pop('event', None)
        super().__init__(*args, **kwargs)
    
    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        
        if email and self.event:
         
            try:
                participant = Participant.objects.get(email=email)
               
                if Registration.objects.filter(event=self.event, participant=participant).exists():
                    raise forms.ValidationError("This email is already registered for this event.")
            except Participant.DoesNotExist:
                pass
        
        return cleaned_data
    
    def save(self):
        email = self.cleaned_data['email']
        name = self.cleaned_data['name']
        
        # Get or create participant
        participant, created = Participant.objects.get_or_create(
            email=email,
            defaults={'name': name}
        )
        
        # Update name if it has changed
        if not created and participant.name != name:
            participant.name = name
            participant.save()
        
        # Create registration
        registration = Registration.objects.create(
            event=self.event,
            participant=participant
        )
        
        return registration