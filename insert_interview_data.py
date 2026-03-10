import os
import django
from django.utils import timezone

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from voicebotsappointment.models import Lead, CallLog

def insert_interview():
    print("🎙️ Inserting 60-Second AI Interview for Alex Rivera...")

    try:
        lead = Lead.objects.get(name="Alex Rivera")
    except Lead.DoesNotExist:
        print("❌ Lead Alex Rivera not found. Run insert_sample_data.py first.")
        return

    transcript = (
        "AI Bot: Hello Alex, this is Sarah from the AI Talent team. Do you have a minute to chat about your background in Python and Django?\n"
        "Alex: Hi Sarah, yes I do. I've been working with Django for about 5 years now, mostly building scalable APIs for AI-driven products.\n"
        "AI Bot: That's great. We noticed your experience with ML integration. How have you handled large datasets in your previous roles?\n"
        "Alex: I usually use Celery for background processing and Postgres with optimized indexing. For the ML part, I've integrated PyTorch models into the Django pipeline for real-time inference.\n"
        "AI Bot: Impressive. And what are your expectations for your next role?\n"
        "Alex: I'm looking for a senior position where I can lead architecture decisions and stay close to the latest AI research.\n"
        "AI Bot: Understood. I'd like to move you to the next round with our Engineering Lead. Does Wednesday at 10 AM work for you?\n"
        "Alex: Yes, that works perfectly. Looking forward to it.\n"
        "AI Bot: Excellent. You'll receive a calendar invite shortly. Have a great day, Alex!"
    )

    CallLog.objects.create(
        lead=lead,
        call_id="call_full_interview_101",
        transcript=transcript,
        summary="Senior AI Developer Alex Rivera confirmed 5+ years of Django experience and PyTorch integration skills. Scheduled technical round for Wednesday 10 AM.",
        duration=60,
        recording_url="https://www.w3schools.com/tags/horse.mp3" # Sample audio
    )

    print("✅ Full 60-second interview log created.")

if __name__ == "__main__":
    insert_interview()
