from django import forms
from .models import Candidate

class CVUploadForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['name', 'email', 'cv_file']
