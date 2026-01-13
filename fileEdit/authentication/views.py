from authentication.utils import generate_jwt_token
from authentication.models import UserProfile
from authentication.serializers import RegisterSerializer
from django.core.serializers import serialize
from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status, permissions, viewsets
from django.contrib.auth import get_user_model

User = get_user_model()


class RegisterView(APIView):
    """User registration view"""

    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()

            UserProfile.objects.create(user=user)
            # Send verification email
            # s
            # Generate tokens
            tokens = generate_jwt_token(user)

            # Send welcome email
            # send_welcome_email(user)

            return Response(
                {
                    "message": "User registered successfully. Please check your email to verify your account.",
                    "user": serializer.data,
                    "token": tokens,
                    "email_verification_required": True,
                },
                status=status.HTTP_201_CREATED,
            )

        return Response(
            {
                "message": serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )
