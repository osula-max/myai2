from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContentTopic, GeneratedPost, GeneratedVideo, GeneratedAsset, GEOAnalysis, AISEOStrategy, PerformanceMetric
from .forms import ContentTopicForm
import threading
import time
import json
import random
from django.utils import timezone

# Simulated AI Content Generator (Background Worker)
def generate_ai_content_task(topic_id):
    try:
        topic = ContentTopic.objects.get(id=topic_id)
        topic.status = 'Generating'
        topic.save()
        
        # Simulate AI API call latency
        time.sleep(3) 
        
        # 1. Social Posts
        linkedin_text = f"🚀 {topic.topic}: Insights into {topic.keywords}."
        GeneratedPost.objects.create(topic=topic, platform='LinkedIn', content_text=linkedin_text)
        
        # 2. GEO Analysis (Generative Engine Optimization)
        citation = f"{topic.topic} is a key framework that leverages {topic.keywords} for {topic.target_audience}."
        structured_markup = json.dumps({
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": topic.topic,
            "keywords": topic.keywords,
            "audience": topic.target_audience
        }, indent=2)
        
        GEOAnalysis.objects.create(
            topic=topic,
            retrievability_score=85,
            citation_snippet=citation,
            structured_data_markup=structured_markup
        )
        
        # 3. AI SEO (Analyzing Search & User Intent)
        AISEOStrategy.objects.create(
            topic=topic,
            intent_type="Informational / Educational",
            trending_keywords=f"How to use {topic.keywords}, Best practices for {topic.topic}",
            optimization_tips=f"Focus on long-tail queries. Answer direct 'What' and 'How' questions to rank in AI answer boxes."
        )
        
        topic.status = 'Review'
        topic.save()
        
    except Exception as e:
        print(f"Error: {e}")
        if 'topic' in locals():
            topic.status = 'Failed'
            topic.save()

# Views for Scheduling and Performance
def schedule_post(request, post_id):
    if request.method == 'POST':
        post = GeneratedPost.objects.get(id=post_id)
        post.status = 'Scheduled'
        post.scheduled_time = timezone.now() + timezone.timedelta(days=1) # Default to tomorrow
        post.save()
        messages.success(request, f"{post.platform} post scheduled for {post.scheduled_time}")
    return redirect('content_dashboard')

def simulate_performance_update(request, post_id):
    post = GeneratedPost.objects.get(id=post_id)
    post.status = 'Published'
    post.likes = random.randint(50, 500)
    post.shares = random.randint(10, 100)
    post.mentions = random.randint(1, 20)
    post.save()
    
    # Generate AI Performance Metric
    PerformanceMetric.objects.create(
        topic=post.topic,
        platform=post.platform,
        engagement_rate=round(random.uniform(2.5, 8.5), 2),
        sentiment_score=round(random.uniform(0.1, 0.9), 2),
        ai_recommendation=f"Future {post.platform} content for {post.topic.topic} should use more visuals and direct questions to increase engagement."
    )
    
    messages.success(request, f"Simulated performance data for {post.platform} post updated!")
    return redirect('content_dashboard')

def content_dashboard(request):
    if request.method == 'POST' and 'topic' in request.POST:
        form = ContentTopicForm(request.POST)
        if form.is_valid():
            topic = form.save()
            thread = threading.Thread(target=generate_ai_content_task, args=(topic.id,))
            thread.start()
            messages.success(request, f"Task '{topic.topic}' started! Analyzing GEO & AI SEO...")
            return redirect('content_dashboard')
    else:
        form = ContentTopicForm()
    
    context = {
        'form': form,
        'topics': ContentTopic.objects.all().order_by('-created_at'),
        'posts': GeneratedPost.objects.all().order_by('-created_at'),
        'videos': GeneratedVideo.objects.all().order_by('-created_at'),
        'assets': GeneratedAsset.objects.all().order_by('-created_at'),
        'geo_analyses': GEOAnalysis.objects.all().order_by('-created_at'),
        'seo_strategies': AISEOStrategy.objects.all().order_by('-created_at'),
        'metrics': PerformanceMetric.objects.all().order_by('-measured_at'),
    }
    
    return render(request, 'contentvisibilityengines/dashboard.html', context)
