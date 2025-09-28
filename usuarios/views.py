from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from .serializers import UserRegisterSerializer


# -------------------------------------------------------------------
# 1. VISTA DE REGISTRO
# -------------------------------------------------------------------
class RegisterView(APIView):
    """
    Vista para manejar el registro de nuevos usuarios.
    """
    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, created = Token.objects.get_or_create(user=user)

            return Response(
                {
                    "message": "Registro exitoso",
                    "user": {
                        "id": user.id,
                        "username": user.username,
                        "email": user.email
                    },
                    "token": token.key
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# -------------------------------------------------------------------
# 2. VISTA DE LOGIN POR EMAIL
# -------------------------------------------------------------------
class EmailLoginView(APIView):
    """
    Login usando email + password
    """
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        if not email or not password:
            return Response({"error": "Email y password son requeridos"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "Usuario no encontrado"}, status=status.HTTP_400_BAD_REQUEST)

        user_auth = authenticate(username=user.username, password=password)

        if not user_auth:
            return Response({"error": "Credenciales inválidas"}, status=status.HTTP_400_BAD_REQUEST)

        token, created = Token.objects.get_or_create(user=user_auth)

        return Response({
            "token": token.key,
            "username": user_auth.username,
            "email": user_auth.email
        }, status=status.HTTP_200_OK)
