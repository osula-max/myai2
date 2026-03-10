from django.db import models

class Lead(models.Model):
    candidate = models.OneToOneField('leadgenerationresearchengines.Candidate', on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    status = models.CharField(max_length=50, default='New', choices=[
        ('New', 'New'),
        ('Calling', 'Calling'),
        ('Interested', 'Interested'),
        ('Scheduled', 'Scheduled'),
        ('Not Interested', 'Not Interested'),
        ('Failed', 'Failed'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.phone_number})"

class Appointment(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE)
    scheduled_time = models.DateTimeField()
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Appt for {self.lead.name} at {self.scheduled_time}"

class CallLog(models.Model):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE)
    call_id = models.CharField(max_length=255, unique=True)
    transcript = models.TextField(blank=True, null=True)
    summary = models.TextField(blank=True, null=True, help_text="4-line interview summary")
    recording_url = models.URLField(blank=True, null=True)
    duration = models.IntegerField(help_text="Duration in seconds", default=0)
    created_at = models.DateTimeField(auto_now_add=True)
