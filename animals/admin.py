from django.contrib import admin
from .models import Animal

class AnimalAdmin(admin.ModelAdmin):
    list_display = ('name', 'species', 'status', 'is_visible', 'arrival_date')
    list_filter = ('species', 'status', 'is_visible')
    search_fields = ('name', 'breed')

    def has_view_permission(self, request, obj=None):
        # Все аутентифицированные видят животных в админке
        return request.user.is_authenticated

    def has_add_permission(self, request):
        if request.user.is_superuser:
            return True
        return hasattr(request.user, 'profile') and request.user.profile.role in ['admin', 'manager']

    def has_change_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return hasattr(request.user, 'profile') and request.user.profile.role in ['admin', 'manager']

    def has_delete_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return hasattr(request.user, 'profile') and request.user.profile.role in ['admin', 'manager']

    def get_readonly_fields(self, request, obj=None):
        # Волонтёры могут только смотреть
        if not request.user.is_superuser and hasattr(request.user, 'profile'):
            if request.user.profile.role == 'volunteer':
                return [field.name for field in self.model._meta.fields]
        return []

admin.site.register(Animal, AnimalAdmin)