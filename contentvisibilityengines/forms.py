from django import forms
from .models import ContentTopic

class ContentTopicForm(forms.ModelForm):
    class Meta:
        model = ContentTopic
        fields = ['topic', 'keywords', 'target_audience', 'brand_voice']
