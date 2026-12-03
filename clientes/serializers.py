import re
from rest_framework import serializers
from .models import Cliente


class ClientePerfilSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)

    class Meta:
        model = Cliente
        fields = ['id', 'username', 'email', 'rut', 'telefono', 'direccion']
        read_only_fields = ['id', 'username', 'email', 'rut']

    def validate_telefono(self, value):
        limpio = value.strip()
        if not re.match(r'^\+?[0-9\s-]{8,15}$', limpio):
            raise serializers.ValidationError("Formato de teléfono inválido.")
        return limpio

    def validate_direccion(self, value):
        limpio = value.strip()
        if len(limpio) < 5:
            raise serializers.ValidationError("La dirección debe tener al menos 5 caracteres.")
        return limpio