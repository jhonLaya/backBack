from rest_framework.views import APIView
from authentication.serializers.auth_serializer import LoginSerializer
from authentication.services.auth_services import AuthServices

class LoginApiView(APIView):

    def __init__(self):
        self.auth_services= AuthServices()


    def post(self, request):
        serializer = LoginSerializer(data= request.data)
        serializer.is_valid(raise_exception= True)

        success, data, msj = self.auth_services.autenticate_user(
            request= request,
            username= serializer.validated_data.get("email"),
            password= serializer.validated_data.get("password")
        )

        if not success:
            