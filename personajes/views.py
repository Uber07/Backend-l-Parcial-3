from rest_framework import viewsets
from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Personaje
from .serializers import PersonajeSerializer
from .filters import PersonajeFilter
from .pagination import PersonajePagination

class PersonajeViewSet(viewsets.ModelViewSet):
    queryset = Personaje.objects.all()
    serializer_class = PersonajeSerializer

    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = PersonajeFilter        # usa los filtros personalizados
    ordering_fields = ['age', 'nombre_personaje']   # dos campos (puede añadir más)
    ordering = ['nombre_personaje']          # orden por defecto
    pagination_class = PersonajePagination   # paginación con page_size=3

    ordering_fields = ['nombre_personaje', 'age', 'school', 'role', 'damage_type', 'combat_class', 'fecha_creacion']