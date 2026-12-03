from rest_framework import serializers
from .models import Categoria, Marca, Producto


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class MarcaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Marca
        fields = ['id', 'nombre']


class ProductoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)
    marca_nombre = serializers.CharField(source='marca.nombre', read_only=True)

    class Meta:
        model = Producto
        fields = [
            'id', 'codigo', 'nombre', 'descripcion',
            'precio', 'stock', 'categoria', 'categoria_nombre',
            'marca', 'marca_nombre', 'video_url', 'enlace',
        ]
        read_only_fields = ['id', 'categoria_nombre', 'marca_nombre']

    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a 0.")
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("El stock no puede ser negativo.")
        return value

    def validate_codigo(self, value):
        codigo_limpio = value.strip().upper()
        if not codigo_limpio.isalnum():
            raise serializers.ValidationError("El código debe ser alfanumérico sin espacios ni símbolos.")
        return codigo_limpio