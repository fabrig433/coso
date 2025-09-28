# usuarios/serializers.py
from rest_framework import serializers
from django.contrib.auth.models import User # Usaremos el modelo de usuario por defecto
from django.contrib.auth.password_validation import validate_password

class UserRegisterSerializer(serializers.ModelSerializer):
    # Campo para confirmar la contraseña, no se mapea al modelo
    password2 = serializers.CharField(style={'input_type': 'password'}, write_only=True)

    class Meta:
        model = User
        # Los campos que queremos recibir de React
        fields = ('username', 'email', 'password', 'password2')
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        # 1. Validación de Contraseñas
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"password2": "Las contraseñas no coinciden."})
        
        # 2. Validación de Complejidad de Contraseña (usando el validador de Django)
        try:
            validate_password(data['password'])
        except Exception as e:
            # Captura y reenvía los errores del validador de Django a DRF
            raise serializers.ValidationError({"password": list(e)})

        return data

    def create(self, validated_data):
        # Eliminar el campo extra 'password2' antes de crear el usuario
        validated_data.pop('password2') 
        
        # Crear la instancia del usuario
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user