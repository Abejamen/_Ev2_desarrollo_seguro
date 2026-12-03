from rest_framework import generics, permissions
from django.shortcuts import get_object_or_404
from .models import Cliente
from .serializers import ClientePerfilSerializer


class MiPerfilAPIView(generics.RetrieveUpdateAPIView):
    serializer_class = ClientePerfilSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return get_object_or_404(Cliente, user=self.request.user)