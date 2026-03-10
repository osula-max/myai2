import requests
import json
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from .models import Lead, Appointment, CallLog

# Configuration (using Vapi as an example)
VAPI_API_KEY = "your_vapi_api_key"
VAPI_OUTBOUND_URL = "https://api.vapi.ai/call/outbound"

@api_view(['POST'])
@permission_classes([AllowAny])
def trigger_voice_call(request, lead_id):
    """Triggers an outbound call for a lead via Vapi/Retell"""
    lead = get_object_or_404(Lead, id=lead_id)
    
    payload = {
        "phoneNumber": lead.phone_number,
        "name": lead.name,
        "assistantId": "your-assistant-id", # Your voice bot's persona
    }
    
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        # In production, this would be an async task
        response = requests.post(VAPI_OUTBOUND_URL, json=payload, headers=headers)
        if response.status_code in [200, 201]:
            call_data = response.json()
            lead.status = 'Calling'
            lead.save()
            return Response({"message": "Call initiated", "call_id": call_data.get('id')})
        return Response({"error": "Failed to trigger call"}, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['POST'])
@permission_classes([AllowAny])
def voice_webhook(request):
    """
    Handles callbacks from Vapi/Retell. 
    Can update appointments or save transcripts.
    """
    data = request.data
    # Determine the event type (e.g., 'call-ended', 'function-call')
    event_type = data.get('type')
    call_id = data.get('call', {}).get('id')
    
    if event_type == 'call.ended':
        # Logic to save the call log and transcript
        # Find the lead by phone number or internal ID
        phone = data.get('call', {}).get('customer', {}).get('number')
        lead = Lead.objects.filter(phone_number=phone).first()
        if lead:
            CallLog.objects.create(
                lead=lead,
                call_id=call_id,
                transcript=data.get('call', {}).get('transcript', ''),
                summary=data.get('call', {}).get('summary', 'Summary not available yet.'),
                recording_url=data.get('call', {}).get('recordingUrl', '')
            )
            # Check if appointment was set in the metadata or transcript
            # (In a real scenario, you'd parse this from the assistant's output)
            return Response({"status": "Success"})

    elif event_type == 'tool.call': # Assistant set an appointment
        # Logic to create the Appointment in the database
        phone = data.get('call', {}).get('customer', {}).get('number')
        lead = Lead.objects.filter(phone_number=phone).first()
        if lead:
            # Assume Vapi sends 'datetime' and 'notes' as tool arguments
            args = data.get('toolCall', {}).get('arguments', {})
            scheduled_time = args.get('datetime')
            Appointment.objects.create(
                lead=lead,
                scheduled_time=scheduled_time,
                notes=args.get('notes', 'Set by Voice Bot')
            )
            lead.status = 'Scheduled'
            lead.save()
            return Response({"results": [{"toolCallId": data.get('toolCall', {}).get('id'), "result": "Appointment scheduled!"}]})

    return Response({"status": "Received"})
