from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import AuthenticationFailed

class AuthServices:
    def autenticate_user(self, request, username, password):
        user = authenticate(request, username=username, password=password)

        if not user:
            return False, None, "User not found"

        refresh = RefreshToken.for_user(user)

        return True, {
            'user': user, 
            'refresh_token': str(refresh),
            'access_token': str(refresh.access_token),
        }, "User Logged succesfully"
