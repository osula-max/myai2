from django.contrib import admin
from .models import Lead, Appointment, CallLog

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone_number', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'phone_number', 'email')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('lead', 'scheduled_time', 'created_at')
    list_filter = ('scheduled_time', 'created_at')
    date_hierarchy = 'scheduled_time'

@admin.register(CallLog)
class CallLogAdmin(admin.ModelAdmin):
    list_display = ('lead', 'call_id', 'created_at', 'duration')
    readonly_fields = ('transcript', 'summary', 'call_id', 'created_at')
    search_fields = ('lead__name', 'call_id', 'transcript', 'summary')
