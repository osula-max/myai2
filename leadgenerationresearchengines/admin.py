from django.contrib import admin
from .models import Candidate

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'is_match', 'extracted_skills', 'uploaded_at')
    list_filter = ('is_match', 'uploaded_at')
    search_fields = ('name', 'email', 'extracted_skills')
    readonly_fields = ('uploaded_at',)
    fieldsets = (
        ('Candidate Info', {'fields': ('name', 'email', 'cv_file')}),
        ('Matching Details', {'fields': ('extracted_skills', 'is_match')}),
        ('Enrichment (Clay/n8n)', {'fields': ('linkedin_url', 'current_company', 'research_summary')}),
        ('Metadata', {'fields': ('uploaded_at',)}),
    )
