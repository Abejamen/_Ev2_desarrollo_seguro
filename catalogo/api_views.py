from rest_framework import generics, permissions
from .models import Producto
from .serializers import ProductoSerializer


class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_staff


class ProductoListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = ProductoSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        queryset = Producto.objects.select_related('categoria', 'marca').all()
        q = self.request.query_params.get('q', '').strip()
        if q:
            queryset = queryset.filter(nombre__icontains=q)
        return queryset


class ProductoDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Producto.objects.select_related('categoria', 'marca').all()
    serializer_class = ProductoSerializer
    permission_classes = [IsAdminOrReadOnly]