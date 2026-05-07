import django_filters
from .models import Project

class ProjectFilter(django_filters.FilterSet):

    title = django_filters.CharFilter(lookup_expr='icontains')

    technology = django_filters.CharFilter(lookup_expr='icontains')

    created_after = django_filters.DateFilter(field_name='created_at', lookup_expr='gte')

    created_before = django_filters.DateFilter(field_name='created_at', lookup_expr='lte')

    class Meta:
        model = Project
        fields = ['difficulty']
    
    #Cuando queremos hacer un get sin personalizar como por ejemplo SELECT * WHERE difficulty = 5
    #Dejamos el nombre de la columna en fields['difficulty']
    #Si queremos un get mas personalizado, utilizamos lookup_expr='exact'