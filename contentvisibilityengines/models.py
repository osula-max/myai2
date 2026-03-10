from django.db import models

class ContentTopic(models.Model):
    topic = models.CharField(max_length=255)
    keywords = models.TextField(help_text="Comma-separated keywords")
    target_audience = models.CharField(max_length=255, default="General")
    brand_voice = models.CharField(max_length=100, default="Professional", help_text="e.g., Professional, Playful, Authoritative")
    status = models.CharField(max_length=50, default='Pending', choices=[
        ('Pending', 'Pending'),
        ('Generating', 'Generating'),
        ('Review', 'Ready for Review'),
        ('Scheduled', 'Scheduled'),
        ('Posted', 'Posted'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.topic

class GeneratedPost(models.Model):
    PLATFORMS = [
        ('LinkedIn', 'LinkedIn'),
        ('Twitter', 'Twitter'),
        ('Facebook', 'Facebook'),
    ]
    
    topic = models.ForeignKey(ContentTopic, on_delete=models.CASCADE)
    platform = models.CharField(max_length=50, choices=PLATFORMS)
    content_text = models.TextField()
    image_prompt = models.TextField(blank=True, null=True)
    image_url = models.URLField(blank=True, null=True)
    is_approved = models.BooleanField(default=False)
    status = models.CharField(max_length=20, default='Draft', choices=[
        ('Draft', 'Draft'),
        ('Scheduled', 'Scheduled'),
        ('Published', 'Published'),
    ])
    scheduled_time = models.DateTimeField(blank=True, null=True)
    
    # Performance Metrics
    likes = models.IntegerField(default=0)
    shares = models.IntegerField(default=0)
    mentions = models.IntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.platform} Post: {self.topic.topic}"

class PerformanceMetric(models.Model):
    topic = models.ForeignKey(ContentTopic, on_delete=models.CASCADE)
    platform = models.CharField(max_length=50)
    engagement_rate = models.FloatField(default=0.0)
    sentiment_score = models.FloatField(default=0.0, help_text="-1.0 to 1.0")
    ai_recommendation = models.TextField(help_text="AI insight for future content based on this data")
    measured_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Metrics for {self.topic.topic} on {self.platform}"

class GeneratedVideo(models.Model):
    topic = models.ForeignKey(ContentTopic, on_delete=models.CASCADE)
    video_prompt = models.TextField()
    video_url = models.URLField(blank=True, null=True)
    status = models.CharField(max_length=50, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Video Prompt for: {self.topic.topic}"

class GeneratedAsset(models.Model):
    ASSET_TYPES = [
        ('Caption', 'Social Media Caption'),
        ('BlogPost', 'Detailed Blog Post'),
        ('ImagePrompt', 'DALL-E Image Prompt'),
    ]
    
    topic = models.ForeignKey(ContentTopic, on_delete=models.CASCADE)
    asset_type = models.CharField(max_length=50, choices=ASSET_TYPES)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.asset_type}: {self.topic.topic}"

class GEOAnalysis(models.Model):
    topic = models.ForeignKey(ContentTopic, on_delete=models.CASCADE)
    retrievability_score = models.IntegerField(help_text="Score 1-100 on how likely AI models will cite this")
    citation_snippet = models.TextField(help_text="Concise, factual snippet optimized for LLM retrieval")
    structured_data_markup = models.TextField(help_text="JSON-LD or Schema.org markup")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"GEO Analysis: {topic.topic}"

class AISEOStrategy(models.Model):
    topic = models.ForeignKey(ContentTopic, on_delete=models.CASCADE)
    intent_type = models.CharField(max_length=100, help_text="Informational, Transactional, etc.")
    trending_keywords = models.TextField(help_text="AI-detected trending search terms")
    optimization_tips = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"AI SEO: {topic.topic}"
