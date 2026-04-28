from rest_framework import serializers
from .models import Animal
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

class AnimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animal
        fields = '__all__'  # или перечислить: id, name, species, breed, description, photo, status, arrival_date, is_visible

    # Чтобы фото возвращалось с полным URL, добавим контекст запроса в представлении
    def get_photo_url(self, obj):
        request = self.context.get('request')
        if obj.photo and request:
            return request.build_absolute_uri(obj.photo.url)
        return None