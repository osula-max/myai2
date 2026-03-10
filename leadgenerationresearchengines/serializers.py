from rest_framework import serializers
from .models import Candidate

class CandidateEnrichmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = ['linkedin_url', 'current_company', 'research_summary']
