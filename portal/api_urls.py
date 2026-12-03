from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from catalogo.api_views import ProductoListCreateAPIView, ProductoDetailAPIView
from clientes.api_views import MiPerfilAPIView

urlpatterns = [
    path('auth/token/', obtain_auth_token, name='api_token_auth'),
    path('productos/', ProductoListCreateAPIView.as_view(), name='api_productos'),
    path('productos/<int:pk>/', ProductoDetailAPIView.as_view(), name='api_producto_detalle'),
    path('perfil/', MiPerfilAPIView.as_view(), name='api_mi_perfil'),
]