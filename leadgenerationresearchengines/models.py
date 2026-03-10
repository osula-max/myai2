from django.db import models

class Candidate(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    cv_file = models.FileField(upload_to='cvs/')
    extracted_skills = models.TextField(blank=True)
    is_match = models.BooleanField(default=False)
    
    # Enrichment fields from Clay/n8n
    linkedin_url = models.URLField(blank=True, null=True)
    current_company = models.CharField(max_length=255, blank=True, null=True)
    research_summary = models.TextField(blank=True, null=True)
    
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
