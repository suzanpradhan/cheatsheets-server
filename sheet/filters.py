from django_filters import rest_framework as filters
from .models import Sheet


class SheetFilter(filters.FilterSet):
    language = filters.CharFilter(field_name='language__name', lookup_expr='exact')

    class Meta:
        model = Sheet
        fields = ["language"]