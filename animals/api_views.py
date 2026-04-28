from rest_framework import viewsets
from .models import Animal
from .serializers import AnimalSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Animal
from .serializers import AnimalSerializer

class AnimalViewSet(viewsets.ModelViewSet):
    queryset = Animal.objects.all()          # <-- добавляем эту строку
    serializer_class = AnimalSerializer

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['species', 'status']
    search_fields = ['name', 'breed', 'description']
    ordering_fields = ['arrival_date', 'name']
    ordering = ['-arrival_date']

    def get_queryset(self):
        if self.request.user.is_authenticated:
            return Animal.objects.all()
        return Animal.objects.filter(is_visible=True)

    def perform_create(self, serializer):
        serializer.save()