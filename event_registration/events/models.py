from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone

class Event(models.Model):
    CATEGORY_CHOICES = [
        ('conference', 'Conference'),
        ('workshop', 'Workshop'),
        ('seminar', 'Seminar'),
        ('webinar', 'Webinar'),
        ('social', 'Social Event'),
    ]
    
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    date = models.DateTimeField()
    venue = models.CharField(max_length=200)
    max_participants = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    
    def __str__(self):
        return self.title
    
    @property
    def registered_count(self):
        return self.registration_set.count()
    
    @property
    def is_full(self):
        return self.registered_count >= self.max_participants

class Participant(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    
    def __str__(self):
        return f"{self.name} ({self.email})"

class Registration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    participant = models.ForeignKey(Participant, on_delete=models.CASCADE)
    registered_on = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['event', 'participant']
    
    def __str__(self):
        return f"{self.participant.name} registered for {self.event.title}"
    
    @property
    def can_cancel(self):
      
        return timezone.now() < (self.event.date - timezone.timedelta(hours=24))