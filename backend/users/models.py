from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    STATUS_CHOICES = (
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )
    
    # Custom fields for The New Hope Foundation roles
    is_team_member = models.BooleanField(default=False)
    is_superadmin = models.BooleanField(default=False)
    
    # Workflow status for Team Members
    registration_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    rejection_remarks = models.TextField(blank=True, default='')

    def __str__(self):
        return self.username
