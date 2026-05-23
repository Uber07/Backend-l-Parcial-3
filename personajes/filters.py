from django_filters import rest_framework as filters
from .models import Personaje

class PersonajeFilter(filters.FilterSet):
    nombre = filters.CharFilter(field_name='nombre_personaje', lookup_expr='icontains')
    age = filters.NumberFilter(field_name='age')
    school = filters.CharFilter(lookup_expr='icontains')
    role = filters.CharFilter(lookup_expr='icontains')
    damage_type = filters.CharFilter(lookup_expr='icontains')
    combat_class = filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Personaje
        fields = ['nombre', 'age', 'school', 'role', 'damage_type', 'combat_class']