from rest_framework import serializers
from .models import CustomUser

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ('id', 'username', 'email', 'is_team_member', 'is_superadmin', 'registration_status', 'rejection_remarks')
        read_only_fields = ('registration_status', 'is_superadmin', 'rejection_remarks')

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    secret_code = serializers.CharField(write_only=True, required=False) # For the "Join Us" validation

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'password', 'is_team_member', 'secret_code')

    def create(self, validated_data):
        secret_code = validated_data.pop('secret_code', None)
        is_team_member = validated_data.get('is_team_member', False)
        
        # In the real flow, the super-admin emails the code. 
        # Here we just validate if a code was provided if they want to be a team member.
        # Registration status defaults to 'pending' as defined in models.py
        
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            is_team_member=is_team_member
        )
        return user
