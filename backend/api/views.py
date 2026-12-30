from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from django.db import models
from .models import Blog, Event, Gallery, ContactMessage, Sponsorship, Subscriber, CarouselItem
from .serializers import (
    BlogSerializer, EventSerializer, GallerySerializer, 
    ContactMessageSerializer, SponsorshipSerializer, SubscriberSerializer, CarouselItemSerializer
)
from .permissions import IsSuperAdmin, IsApprovedTeamMember, ReadOnlyOrAdmin

class BlogViewSet(viewsets.ModelViewSet):
    serializer_class = BlogSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsApprovedTeamMember()]
        return [permissions.AllowAny()]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_anonymous or (not user.is_superadmin and not user.is_team_member):
            qs = Blog.objects.filter(status='approved')
        elif user.is_superadmin:
            qs = Blog.objects.all()
        else:
            # Team members see approved blogs + their own pending blogs
            qs = Blog.objects.filter(models.Q(status='approved') | models.Q(author=user))
        
        highlighted = self.request.query_params.get('highlighted')
        if highlighted == 'true':
            qs = qs.filter(is_highlighted=True)
        return qs

    def perform_create(self, serializer):
        # Auto-assign author and set status to pending for team members
        status = 'approved' if self.request.user.is_superadmin else 'pending'
        serializer.save(author=self.request.user, status=status)

    def perform_update(self, serializer):
        # Reset status to pending when edited by a team member
        status = 'approved' if self.request.user.is_superadmin else 'pending'
        serializer.save(status=status)

class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsApprovedTeamMember()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        user = self.request.user
        if user.is_anonymous or (not user.is_superadmin and not user.is_team_member):
            qs = Event.objects.filter(status='approved')
        elif user.is_superadmin:
            qs = Event.objects.all()
        else:
            qs = Event.objects.filter(models.Q(status='approved') | models.Q(author=user))
            
        highlighted = self.request.query_params.get('highlighted')
        if highlighted == 'true':
            qs = qs.filter(is_highlighted=True)
        return qs

    def perform_create(self, serializer):
        status = 'approved' if self.request.user.is_superadmin else 'pending'
        serializer.save(author=self.request.user, status=status)

    def perform_update(self, serializer):
        status = 'approved' if self.request.user.is_superadmin else 'pending'
        serializer.save(status=status)

class GalleryViewSet(viewsets.ModelViewSet):
    serializer_class = GallerySerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsApprovedTeamMember()]
        return [permissions.AllowAny()]

    def get_queryset(self):
        user = self.request.user
        if user.is_anonymous or (not user.is_superadmin and not user.is_team_member):
            return Gallery.objects.filter(status='approved').order_by('-timestamp')
        if user.is_superadmin:
            return Gallery.objects.all().order_by('-timestamp')
        return Gallery.objects.filter(models.Q(status='approved') | models.Q(uploaded_by=user)).order_by('-timestamp')

    def perform_create(self, serializer):
        status = 'approved' if self.request.user.is_superadmin else 'pending'
        serializer.save(uploaded_by=self.request.user, status=status)

    def perform_update(self, serializer):
        status = 'approved' if self.request.user.is_superadmin else 'pending'
        serializer.save(status=status)

class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    
    def get_permissions(self):
        if self.action == 'create':
            return [permissions.AllowAny()]
        return [IsSuperAdmin()]

class SponsorshipViewSet(viewsets.ModelViewSet):
    queryset = Sponsorship.objects.all()
    serializer_class = SponsorshipSerializer
    
    def get_permissions(self):
        if self.action == 'create':
            return [permissions.AllowAny()]
        return [IsSuperAdmin()]

class SubscriberViewSet(viewsets.ModelViewSet):
    queryset = Subscriber.objects.all()
    serializer_class = SubscriberSerializer
    
    def get_permissions(self):
        if self.action == 'create':
            return [permissions.AllowAny()]
        return [IsSuperAdmin()]

class CarouselItemViewSet(viewsets.ModelViewSet):
    queryset = CarouselItem.objects.all()
    serializer_class = CarouselItemSerializer
    
    def get_queryset(self):
        user = self.request.user
        if user.is_anonymous:
            return CarouselItem.objects.filter(status='approved')
        if user.is_superadmin:
            return CarouselItem.objects.all()
        # Team members see approved items + their own pending items
        return CarouselItem.objects.filter(models.Q(status='approved') | models.Q(author=user))

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsApprovedTeamMember()]
        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        status = 'approved' if self.request.user.is_superadmin else 'pending'
        serializer.save(status=status, author=self.request.user)

    def perform_update(self, serializer):
        status = 'approved' if self.request.user.is_superadmin else 'pending'
        serializer.save(status=status)
