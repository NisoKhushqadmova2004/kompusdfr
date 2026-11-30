import django_filters
from .models import MenuItem, Complaint


class MenuFilter(django_filters.FilterSet):
    class Meta:
        model = MenuItem
        fields = ['day', 'meal_type', 'mess', 'is_veg']


class ComplaintFilter(django_filters.FilterSet):
    class Meta:
        model = Complaint
        fields = ['status', 'category', 'mess']
