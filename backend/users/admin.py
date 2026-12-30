from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.shortcuts import render
from django.http import HttpResponseRedirect
from .models import CustomUser


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'is_team_member', 'is_superadmin', 'registration_status', 'is_active']
    list_filter = ['is_team_member', 'registration_status', 'is_superadmin', 'is_active']
    fieldsets = UserAdmin.fieldsets + (
        ('Foundation Roles & Status', {'fields': ('is_team_member', 'is_superadmin', 'registration_status')}),
        ('Rejection Info', {
            'fields': ('rejection_remarks',),
            'classes': ('collapse',),
        }),
    )

    actions = ['approve_users', 'reject_users', 'make_team_members', 'make_admins', 'delete_users']

    def approve_users(self, request, queryset):
        updated = queryset.update(registration_status='approved', rejection_remarks='')
        self.message_user(request, f'Selected user(s) approved.')
    approve_users.short_description = "Approve selected user(s)"

    def reject_users(self, request, queryset):
        """Bulk reject with optional remarks via intermediate page."""
        if 'apply' in request.POST:
            remarks = request.POST.get('rejection_remarks', '')
            updated = queryset.update(registration_status='rejected', rejection_remarks=remarks)
            self.message_user(request, f'{updated} user(s) rejected.')
            return HttpResponseRedirect(request.get_full_path())

        item_count = queryset.count()
        return render(request, 'admin/reject_with_remarks.html', {
            'queryset': queryset,
            'item_type': 'User(s)',
            'item_label': f'{item_count} selected user(s)',
            'cancel_url': request.META.get('HTTP_REFERER', '../'),
            'action_name': 'reject_users',
            'opts': self.model._meta,
            'title': 'Reject Users with Remarks',
        })
    reject_users.short_description = "Reject selected user(s)"

    def make_team_members(self, request, queryset):
        updated = queryset.update(is_team_member=True)
        self.message_user(request, f'Selected user(s) made team members.')
    make_team_members.short_description = "Make selected user(s) team members"

    def make_admins(self, request, queryset):
        updated = queryset.update(is_superadmin=True, is_staff=True)
        self.message_user(request, f'Selected user(s) made Admin.')
    make_admins.short_description = "Make selected user(s) Admin"

    def delete_users(self, request, queryset):
        return admin.actions.delete_selected(self, request, queryset)
    delete_users.short_description = "Delete selected user(s)"

    def get_actions(self, request):
        actions = super().get_actions(request)
        if 'delete_selected' in actions:
            del actions['delete_selected']
        return actions

admin.site.register(CustomUser, CustomUserAdmin)
