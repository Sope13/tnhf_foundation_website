from django.db import models
from django.conf import settings

STATUS_CHOICES = (
    ('pending', 'Pending Approval'),
    ('approved', 'Approved'),
    ('rejected', 'Rejected'),
)

CATEGORY_CHOICES = (
    ('stories', 'Stories'),
    ('news', 'News'),
    ('posters', 'Posters'),
)

class Blog(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='blogs/', null=True, blank=True)
    content = models.TextField()  # Will hold Rich Text content later
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    rejection_remarks = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    is_highlighted = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class CarouselItem(models.Model):
    media_file = models.FileField(upload_to='carousel/')
    caption = models.CharField(max_length=255, blank=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    rejection_remarks = models.TextField(blank=True, default='')
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.caption or f"Carousel Item {self.id}"

class Event(models.Model):
    EVENT_TYPES = (
        ('past', 'Past'),
        ('ongoing', 'Ongoing'),
        ('future', 'Future'),
    )
    name = models.CharField(max_length=255)
    description = models.TextField()
    details = models.TextField(blank=True, null=True)
    date = models.DateField()
    place = models.CharField(max_length=255, blank=True, null=True)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES, default='future')
    poster_media = models.FileField(upload_to='event_media/', blank=True, null=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    rejection_remarks = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    is_highlighted = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Gallery(models.Model):
    media_file = models.FileField(upload_to='gallery/')
    caption = models.CharField(max_length=255, blank=True)
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    rejection_remarks = models.TextField(blank=True, default='')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Media by {self.uploaded_by.username} - {self.timestamp.date()}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    rejection_remarks = models.TextField(blank=True, default='')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} ({self.email})"

class Sponsorship(models.Model):
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    event_targeted = models.CharField(max_length=255, blank=True)
    donation_type = models.CharField(max_length=100) # e.g., "Cash", "Clothes", etc.
    expected_timeframe = models.CharField(max_length=100)
    message = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    rejection_remarks = models.TextField(blank=True, default='')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sponsorship by {self.name}"

class Subscriber(models.Model):
    endpoint_url = models.URLField()
    auth_keys = models.TextField() # Basic storage strategy for PWA push keys
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    rejection_remarks = models.TextField(blank=True, default='')
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.endpoint_url
