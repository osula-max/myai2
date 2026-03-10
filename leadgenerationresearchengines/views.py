import PyPDF2
from docx import Document
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
import requests
import json
import threading
import time

# Forms
from .forms import CVUploadForm
from contentvisibilityengines.forms import ContentTopicForm

# Models
from .models import Candidate
from voicebotsappointment.models import Lead, Appointment, CallLog
from contentvisibilityengines.models import ContentTopic, GeneratedPost, GeneratedVideo, GeneratedAsset, GEOAnalysis, AISEOStrategy, PerformanceMetric
from contentvisibilityengines.views import generate_ai_content_task # Import the robust one
from django.utils import timezone

# API Imports
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from .serializers import CandidateEnrichmentSerializer

# --- HELPER FUNCTIONS ---
def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def extract_text_from_docx(file):
    doc = Document(file)
    text = ""
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"
    return text

# --- API VIEWS ---
@api_view(['POST'])
@permission_classes([AllowAny])
def update_candidate_enrichment(request, pk):
    try:
        candidate = Candidate.objects.get(pk=pk)
        serializer = CandidateEnrichmentSerializer(candidate, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Enriched!"})
    except Candidate.DoesNotExist:
        return Response({"error": "Not found"}, status=404)
    return Response(serializer.errors, status=400)

# --- THE UNIFIED DASHBOARD ---
def unified_dashboard(request):
    cv_form = CVUploadForm()
    content_form = ContentTopicForm()

    if request.method == 'POST':
        # 1. Handle CV Upload
        if 'name' in request.POST: # Simple check for CV form
            cv_form = CVUploadForm(request.POST, request.FILES)
            if cv_form.is_valid():
                cv = cv_form.save(commit=False)
                cv_file = request.FILES['cv_file']
                file_ext = cv_file.name.split('.')[-1].lower()
                
                text = ""
                try:
                    if file_ext == 'pdf': text = extract_text_from_pdf(cv_file)
                    elif file_ext == 'docx': text = extract_text_from_docx(cv_file)
                except Exception as e:
                    messages.error(request, f"File Parsing Error: {e}")
                    return redirect('unified_dashboard')

                # Basic AI-like matching logic
                target_skills = ["AI", "Python", "React", "Django"]
                found = [s for s in target_skills if s.lower() in text.lower()]
                
                if found:
                    cv.extracted_skills = ", ".join(found)
                    cv.is_match = True
                    cv.save()
                    
                    # Create Lead for Voice Bot
                    lead, created = Lead.objects.get_or_create(
                        candidate=cv, 
                        defaults={'name': cv.name, 'email': cv.email, 'phone_number': '+1555000000', 'status': 'New'}
                    )
                    
                    messages.success(request, f"CV Match! Automated Lead '{cv.name}' created for Voice Bot outreach.")
                else:
                    cv.save()
                    messages.warning(request, "CV processed but no direct skill match found.")
                return redirect('unified_dashboard')

        # 2. Handle Content Strategy
        elif 'topic' in request.POST:
            content_form = ContentTopicForm(request.POST)
            if content_form.is_valid():
                topic = content_form.save()
                # Use the robust task from contentvisibilityengines
                threading.Thread(target=generate_ai_content_task, args=(topic.id,)).start()
                messages.success(request, f"Multimodal Content Strategy for '{topic.topic}' initiated.")
                return redirect('unified_dashboard')

    context = {
        'cv_form': cv_form,
        'content_form': content_form,
        
        # Stats
        'match_count': Candidate.objects.filter(is_match=True).count(),
        'total_leads': Lead.objects.count(),
        'total_posts': GeneratedPost.objects.count(),
        
        # Business Flow Data
        'active_leads': Lead.objects.all().order_by('-created_at')[:5],
        'upcoming_interviews': Appointment.objects.all().order_by('-scheduled_time')[:5],
        'recent_calls': CallLog.objects.all().order_by('-created_at')[:5],
        
        # Content Flow Data
        'generated_posts': GeneratedPost.objects.all().order_by('-created_at')[:6],
        'generated_videos': GeneratedVideo.objects.all().order_by('-created_at')[:3],
        'generated_assets': GeneratedAsset.objects.all().order_by('-created_at')[:4],
        'geo_analyses': GEOAnalysis.objects.all().order_by('-created_at')[:3],
        'seo_strategies': AISEOStrategy.objects.all().order_by('-created_at')[:3],
        'performance_metrics': PerformanceMetric.objects.all().order_by('-measured_at')[:4],
    }
    return render(request, 'leadgenerationresearchengines/unified_dashboard.html', context)
