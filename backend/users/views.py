from rest_framework import generics, permissions, status, viewsets
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import authenticate
from .models import CustomUser
from .serializers import RegisterSerializer, UserSerializer
from api.permissions import IsSuperAdmin

class RegisterView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer

    def post(self, request, *args, **kwargs):
        secret_code = request.data.get('secret_code')
        if request.data.get('is_team_member') and secret_code != 'NEWHOPE2026':
            return Response(
                {"error": "Invalid secret access code for team member registration."},
                status=status.HTTP_400_BAD_REQUEST
            )
        return super().post(request, *args, **kwargs)


class CustomLoginView(TokenObtainPairView):
    """Override default JWT login to enforce registration_status checks."""

    def post(self, request, *args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')

        # Authenticate credentials first
        user = authenticate(request, username=username, password=password)

        if user is None:
            return Response(
                {"detail": "No active account found with the given credentials."},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # Superadmins always get in
        if user.is_superadmin:
            return super().post(request, *args, **kwargs)

        # For team members: enforce registration_status
        if user.is_team_member:
            if user.registration_status == 'rejected':
                return Response(
                    {"detail": "Your registration has been rejected. Please contact the foundation admin."},
                    status=status.HTTP_403_FORBIDDEN
                )
            if user.registration_status == 'pending':
                return Response(
                    {"detail": "Your registration is still pending admin approval. Please check back later."},
                    status=status.HTTP_403_FORBIDDEN
                )

        return super().post(request, *args, **kwargs)


class UserDetailView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = (permissions.IsAuthenticated,)

    def get_object(self):
        return self.request.user

class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsSuperAdmin]
