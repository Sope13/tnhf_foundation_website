from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    BlogViewSet, EventViewSet, GalleryViewSet, 
    ContactMessageViewSet, SponsorshipViewSet, SubscriberViewSet,
    CarouselItemViewSet
)
from users.views import UserViewSet

router = DefaultRouter()
router.register(r'blogs', BlogViewSet, basename='blog')
router.register(r'events', EventViewSet, basename='event')
router.register(r'gallery', GalleryViewSet, basename='gallery')
router.register(r'contact', ContactMessageViewSet, basename='contact')
router.register(r'sponsorship', SponsorshipViewSet, basename='sponsorship')
router.register(r'subscribers', SubscriberViewSet, basename='subscriber')
router.register(r'carousel', CarouselItemViewSet, basename='carousel')
router.register(r'management/users', UserViewSet, basename='user-mgmt')

urlpatterns = [
    path('', include(router.urls)),
]
