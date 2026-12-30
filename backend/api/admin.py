from django.contrib import admin
from django.utils.html import format_html
from django.urls import path, reverse
from django.shortcuts import redirect, render
from django.http import HttpResponseRedirect
from .models import Blog, Event, Gallery, ContactMessage, Sponsorship, Subscriber, CarouselItem


# ──────────────────────────────────────────────────
# Custom bulk actions
# ──────────────────────────────────────────────────
def approve_requests(modeladmin, request, queryset):
    updated = queryset.update(status='approved', rejection_remarks='')
    modeladmin.message_user(request, f'Selected request(s) approved.')
approve_requests.short_description = "Approve selected request(s)"


def reject_requests(modeladmin, request, queryset):
    """Bulk reject: uses an intermediate page for optional remarks."""
    if 'apply' in request.POST:
        remarks = request.POST.get('rejection_remarks', '')
        updated = queryset.update(status='rejected', rejection_remarks=remarks)
        modeladmin.message_user(request, f'{updated} request(s) rejected.')
        return HttpResponseRedirect(request.get_full_path())

    item_count = queryset.count()
    return render(request, 'admin/reject_with_remarks.html', {
        'queryset': queryset,
        'item_type': modeladmin.model._meta.verbose_name_plural.title(),
        'item_label': f'{item_count} selected item(s)',
        'cancel_url': request.META.get('HTTP_REFERER', '../'),
        'action_name': 'reject_requests',
        'opts': modeladmin.model._meta,
        'title': 'Reject with Remarks',
    })
reject_requests.short_description = "Reject selected request(s)"


# ──────────────────────────────────────────────────
# Base admin class with approve/reject workflow
# ──────────────────────────────────────────────────
class BaseRequestAdmin(admin.ModelAdmin):
    actions = [approve_requests, reject_requests]
    readonly_fields_extra = ('rejection_remarks',)

    def get_readonly_fields(self, request, obj=None):
        readonly = list(super().get_readonly_fields(request, obj) or [])
        if obj and obj.status != 'rejected':
            readonly.append('rejection_remarks')
        return readonly

    def get_fieldsets(self, request, obj=None):
        fieldsets = super().get_fieldsets(request, obj)
        # Make sure rejection_remarks appears in the admin form
        return fieldsets

    def get_actions(self, request):
        actions = super().get_actions(request)
        if 'delete_selected' in actions:
            func, name, desc = actions['delete_selected']
            actions['delete_selected'] = (func, name, "Delete selected items")
        return actions


# ──────────────────────────────────────────────────
# Blog
# ──────────────────────────────────────────────────
@admin.register(Blog)
class BlogAdmin(BaseRequestAdmin):
    list_display = ('title', 'category', 'author', 'status', 'created_at')
    list_filter = ('status', 'category')
    search_fields = ('title', 'content')
    fieldsets = (
        (None, {
            'fields': ('title', 'image', 'content', 'category', 'author', 'status', 'is_highlighted'),
        }),
        ('Rejection Info', {
            'fields': ('rejection_remarks',),
            'classes': ('collapse',),
        }),
    )


# ──────────────────────────────────────────────────
# Event
# ──────────────────────────────────────────────────
@admin.register(Event)
class EventAdmin(BaseRequestAdmin):
    list_display = ('name', 'date', 'place', 'event_type', 'status')
    list_filter = ('event_type', 'status')
    fieldsets = (
        (None, {
            'fields': ('name', 'description', 'details', 'date', 'place', 'event_type', 'poster_media', 'author', 'status', 'is_highlighted'),
        }),
        ('Rejection Info', {
            'fields': ('rejection_remarks',),
            'classes': ('collapse',),
        }),
    )


# ──────────────────────────────────────────────────
# Gallery
# ──────────────────────────────────────────────────
@admin.register(Gallery)
class GalleryAdmin(BaseRequestAdmin):
    list_display = ('id', 'display_media', 'uploaded_by', 'status', 'individual_actions', 'timestamp')
    list_filter = ('status',)
    fieldsets = (
        (None, {
            'fields': ('media_file', 'caption', 'uploaded_by', 'status'),
        }),
        ('Rejection Info', {
            'fields': ('rejection_remarks',),
            'classes': ('collapse',),
        }),
    )

    def display_media(self, obj):
        if obj.media_file:
            url = obj.media_file.url
            ext = url.split('.')[-1].lower()
            if ext in ['jpg', 'jpeg', 'png', 'gif', 'webp']:
                return format_html('<img src="{}" style="width: 100px; border-radius: 5px;" />', url)
            elif ext in ['mp4', 'webm', 'ogg', 'mov']:
                return format_html('<video src="{}" style="width: 150px; border-radius: 5px;" muted></video>', url)
            return format_html('<a href="{}" target="_blank">View File</a>', url)
        return "No file"
    display_media.short_description = 'Preview'

    def individual_actions(self, obj):
        approve_url = reverse('admin:gallery-approve', args=[obj.pk])
        reject_url = reverse('admin:gallery-reject', args=[obj.pk])
        delete_url = reverse('admin:api_gallery_delete', args=[obj.pk])
        return format_html(
            '<a class="button" href="{}" style="background: #28a745; color: white; padding: 5px 10px; border-radius: 3px; text-decoration: none; margin-right: 5px;">Approve</a>'
            '<a class="button" href="{}" style="background: #dc3545; color: white; padding: 5px 10px; border-radius: 3px; text-decoration: none; margin-right: 5px;">Reject</a>'
            '<a class="button" href="{}" style="background: #6c757d; color: white; padding: 5px 10px; border-radius: 3px; text-decoration: none;">Delete</a>',
            approve_url, reject_url, delete_url
        )
    individual_actions.short_description = 'Quick Actions'

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:pk>/approve/', self.admin_site.admin_view(self.approve_item), name='gallery-approve'),
            path('<int:pk>/reject/', self.admin_site.admin_view(self.reject_item), name='gallery-reject'),
        ]
        return custom_urls + urls

    def approve_item(self, request, pk):
        item = self.get_object(request, pk)
        if item:
            item.status = 'approved'
            item.rejection_remarks = ''
            item.save()
            self.message_user(request, "Item approved successfully.")
        return redirect('admin:api_gallery_changelist')

    def reject_item(self, request, pk):
        item = self.get_object(request, pk)
        if not item:
            return redirect('admin:api_gallery_changelist')
        if request.method == 'POST':
            remarks = request.POST.get('rejection_remarks', '')
            item.status = 'rejected'
            item.rejection_remarks = remarks
            item.save()
            self.message_user(request, "Item rejected.")
            return redirect('admin:api_gallery_changelist')
        return render(request, 'admin/reject_with_remarks.html', {
            'item_type': 'Gallery Item',
            'item_label': str(item),
            'cancel_url': reverse('admin:api_gallery_changelist'),
            'title': 'Reject Gallery Item',
            'opts': self.model._meta,
        })


# ──────────────────────────────────────────────────
# ContactMessage
# ──────────────────────────────────────────────────
@admin.register(ContactMessage)
class ContactMessageAdmin(BaseRequestAdmin):
    list_display = ('name', 'email', 'status', 'timestamp')
    list_filter = ('status',)
    fieldsets = (
        (None, {
            'fields': ('name', 'email', 'message', 'status'),
        }),
        ('Rejection Info', {
            'fields': ('rejection_remarks',),
            'classes': ('collapse',),
        }),
    )


# ──────────────────────────────────────────────────
# Sponsorship
# ──────────────────────────────────────────────────
@admin.register(Sponsorship)
class SponsorshipAdmin(BaseRequestAdmin):
    list_display = ('name', 'donation_type', 'status', 'message', 'timestamp')
    list_filter = ('status',)
    fieldsets = (
        (None, {
            'fields': ('name', 'phone', 'email', 'event_targeted', 'donation_type', 'expected_timeframe', 'message', 'status'),
        }),
        ('Rejection Info', {
            'fields': ('rejection_remarks',),
            'classes': ('collapse',),
        }),
    )


# ──────────────────────────────────────────────────
# Subscriber
# ──────────────────────────────────────────────────
@admin.register(Subscriber)
class SubscriberAdmin(BaseRequestAdmin):
    list_display = ('endpoint_url', 'status', 'subscribed_at')
    list_filter = ('status',)
    fieldsets = (
        (None, {
            'fields': ('endpoint_url', 'auth_keys', 'status'),
        }),
        ('Rejection Info', {
            'fields': ('rejection_remarks',),
            'classes': ('collapse',),
        }),
    )


# ──────────────────────────────────────────────────
# CarouselItem
# ──────────────────────────────────────────────────
@admin.register(CarouselItem)
class CarouselItemAdmin(BaseRequestAdmin):
    list_display = ('caption', 'display_media', 'status', 'order', 'individual_actions', 'created_at')
    list_filter = ('status',)
    list_editable = ('order',)
    fieldsets = (
        (None, {
            'fields': ('media_file', 'caption', 'author', 'status', 'order'),
        }),
        ('Rejection Info', {
            'fields': ('rejection_remarks',),
            'classes': ('collapse',),
        }),
    )

    def display_media(self, obj):
        if obj.media_file:
            url = obj.media_file.url
            ext = url.split('.')[-1].lower()
            if ext in ['jpg', 'jpeg', 'png', 'gif', 'webp']:
                return format_html('<img src="{}" style="width: 100px; border-radius: 5px;" />', url)
            elif ext in ['mp4', 'webm', 'ogg', 'mov']:
                return format_html('<video src="{}" style="width: 150px; border-radius: 5px;" muted></video>', url)
            return format_html('<a href="{}" target="_blank">View File</a>', url)
        return "No file"
    display_media.short_description = 'Preview'

    def individual_actions(self, obj):
        approve_url = reverse('admin:carousel-approve', args=[obj.pk])
        reject_url = reverse('admin:carousel-reject', args=[obj.pk])
        delete_url = reverse('admin:api_carouselitem_delete', args=[obj.pk])
        return format_html(
            '<a class="button" href="{}" style="background: #28a745; color: white; padding: 5px 10px; border-radius: 3px; text-decoration: none; margin-right: 5px;">Approve</a>'
            '<a class="button" href="{}" style="background: #dc3545; color: white; padding: 5px 10px; border-radius: 3px; text-decoration: none; margin-right: 5px;">Reject</a>'
            '<a class="button" href="{}" style="background: #6c757d; color: white; padding: 5px 10px; border-radius: 3px; text-decoration: none;">Delete</a>',
            approve_url, reject_url, delete_url
        )
    individual_actions.short_description = 'Quick Actions'

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:pk>/approve/', self.admin_site.admin_view(self.approve_item), name='carousel-approve'),
            path('<int:pk>/reject/', self.admin_site.admin_view(self.reject_item), name='carousel-reject'),
        ]
        return custom_urls + urls

    def approve_item(self, request, pk):
        item = self.get_object(request, pk)
        if item:
            item.status = 'approved'
            item.rejection_remarks = ''
            item.save()
            self.message_user(request, "Slide approved successfully.")
        return redirect('admin:api_carouselitem_changelist')

    def reject_item(self, request, pk):
        item = self.get_object(request, pk)
        if not item:
            return redirect('admin:api_carouselitem_changelist')
        if request.method == 'POST':
            remarks = request.POST.get('rejection_remarks', '')
            item.status = 'rejected'
            item.rejection_remarks = remarks
            item.save()
            self.message_user(request, "Slide rejected.")
            return redirect('admin:api_carouselitem_changelist')
        return render(request, 'admin/reject_with_remarks.html', {
            'item_type': 'Carousel Slide',
            'item_label': str(item),
            'cancel_url': reverse('admin:api_carouselitem_changelist'),
            'title': 'Reject Carousel Slide',
            'opts': self.model._meta,
        })
