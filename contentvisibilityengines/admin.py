from django.contrib import admin
from .models import ContentTopic, GeneratedPost

@admin.register(ContentTopic)
class ContentTopicAdmin(admin.ModelAdmin):
    list_display = ('topic', 'target_audience', 'status', 'created_at')
    list_filter = ('status', 'created_at', 'target_audience')
    search_fields = ('topic', 'keywords')

@admin.register(GeneratedPost)
class GeneratedPostAdmin(admin.ModelAdmin):
    list_display = ('platform', 'topic', 'is_approved', 'scheduled_time', 'created_at')
    list_filter = ('platform', 'is_approved', 'created_at')
    search_fields = ('content_text', 'topic__topic')
    list_editable = ('is_approved', 'scheduled_time')
    date_hierarchy = 'scheduled_time'
