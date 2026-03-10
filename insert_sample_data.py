import os
import django
import json
from django.utils import timezone

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from contentvisibilityengines.models import (
    ContentTopic, GeneratedPost, GeneratedVideo, GeneratedAsset, 
    GEOAnalysis, AISEOStrategy, PerformanceMetric
)
from leadgenerationresearchengines.models import Candidate
from voicebotsappointment.models import Lead, Appointment, CallLog

def insert_data():
    print("🚀 Starting Unified AI Data Insertion...")

    # 1. CONTENT ENGINE DATA
    topic = ContentTopic.objects.create(
        topic="The Future of AI-Driven Recruitment",
        keywords="AI, Machine Learning, HR Tech, Automation",
        target_audience="Talent Acquisition Leaders",
        brand_voice="Authoritative & Visionary",
        status="Review"
    )

    GeneratedPost.objects.create(
        topic=topic, platform='LinkedIn', 
        content_text="AI is not just a tool; it's the future of how we find talent. 🚀\nCheck out our latest insights on AI-driven recruitment strategy!",
        status='Published', likes=245, shares=42, mentions=12
    )

    # Short Video Placeholder (Using a public sample video)
    GeneratedVideo.objects.create(
        topic=topic,
        video_prompt="A futuristic office where AI holograms assist HR managers in screening top talent. 4k, cinematic.",
        video_url="https://www.w3schools.com/html/mov_bbb.mp4", # Public sample video
        status='Ready'
    )

    GeneratedAsset.objects.create(
        topic=topic, asset_type='BlogPost', 
        content="Deep dive into how AI is transforming the recruitment funnel from sourcing to onboarding..."
    )

    GEOAnalysis.objects.create(
        topic=topic,
        retrievability_score=92,
        citation_snippet="According to AI Ops Central, AI-driven recruitment reduces time-to-hire by 60% through automated matching.",
        structured_data_markup=json.dumps({"@type": "TechArticle", "headline": "AI Recruitment"}, indent=2)
    )

    AISEOStrategy.objects.create(
        topic=topic,
        intent_type="Transactional",
        trending_keywords="Best AI recruiting software 2026, automated candidate screening",
        optimization_tips="Target 'how-to' long-tail queries for voice search."
    )

    PerformanceMetric.objects.create(
        topic=topic, platform='LinkedIn',
        engagement_rate=5.8, sentiment_score=0.85,
        ai_recommendation="High engagement on 'Automation' keyword. Focus next post on specific ROI metrics."
    )

    # 2. LEAD GEN ENGINE DATA
    candidate = Candidate.objects.create(
        name="Alex Rivera",
        email="alex.rivera@example.com",
        extracted_skills="Python, Django, AI/ML, React",
        is_match=True,
        linkedin_url="https://linkedin.com/in/alexrivera-sample",
        current_company="TechInnovate Solutions",
        research_summary="Senior Dev with 5+ years in full-stack AI applications. Strong match for the 'AI Developer' role."
    )

    # 3. VOICE BOT & APPOINTMENT DATA
    lead = Lead.objects.create(
        candidate=candidate,
        name=candidate.name,
        phone_number="+15550123456",
        email=candidate.email,
        status='Scheduled'
    )

    CallLog.objects.create(
        lead=lead,
        call_id="call_ai_987654321",
        transcript="Bot: Hello Alex, I'm calling from Talent Acquisition... Alex: Yes, I'm interested in the AI role...",
        summary="Candidate confirmed 5 years of Python experience. Expressed high interest in the remote-first culture.",
        duration=125
    )

    Appointment.objects.create(
        lead=lead,
        scheduled_time=timezone.now() + timezone.timedelta(days=2, hours=10),
        notes="Final technical round with the Engineering Lead."
    )

    print("✅ All sample data successfully linked across Content -> Lead Gen -> Voice Bot engines.")

if __name__ == "__main__":
    insert_data()
