from rest_framework import permissions

class IsSuperAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_superadmin)

class IsApprovedTeamMember(permissions.BasePermission):
    message = "You must be an approved team member to perform this action."
    
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            self.message = "Authentication required."
            return False
        if not request.user.is_team_member:
            self.message = "Only team members can perform this action."
            return False
        if request.user.registration_status != 'approved':
            self.message = f"Your registration status is '{request.user.registration_status}'. Please wait for admin approval."
            return False
        return True

class ReadOnlyOrAdmin(permissions.BasePermission):
    """
    Custom permission to allow read-only access for viewers, 
    but only showing approved content.
    """
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_authenticated)
