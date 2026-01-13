from rest_framework_simplejwt.tokens import RefreshToken
import string
import secrets


def genrate_verification_token(user):
    alphabet = string.ascii_letters + string.digits
    token = "".join(secrets.choice(alphabet) for _ in range(64))
    return token


def generate_jwt_token(user):
    """Generate JWT token for user"""
    refresh = RefreshToken.for_user(user)
    return {
        "refresh_token": str(refresh),
        "access_token": str(refresh.access_token),
    }
