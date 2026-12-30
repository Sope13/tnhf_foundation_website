from rest_framework import serializers
from .models import Blog, Event, Gallery, ContactMessage, Sponsorship, Subscriber, CarouselItem

class BlogSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    
    class Meta:
        model = Blog
        fields = '__all__'
        read_only_fields = ('status', 'author', 'created_at')

class EventSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    
    class Meta:
        model = Event
        fields = '__all__'
        read_only_fields = ('status', 'author')

class GallerySerializer(serializers.ModelSerializer):
    uploaded_by_name = serializers.CharField(source='uploaded_by.username', read_only=True)

    class Meta:
        model = Gallery
        fields = '__all__'
        read_only_fields = ('status', 'uploaded_by', 'timestamp')

class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'

class SponsorshipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sponsorship
        fields = '__all__'

class CarouselItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarouselItem
        fields = '__all__'
        read_only_fields = ('status', 'author', 'created_at')

class SubscriberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subscriber
        fields = '__all__'
