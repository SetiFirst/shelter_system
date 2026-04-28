from django.contrib import admin
from .models import Article

class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'is_published', 'created_at')
    list_filter = ('is_published',)
    search_fields = ('title', 'content')

    def has_view_permission(self, request, obj=None):
        return request.user.is_authenticated

    def has_add_permission(self, request):
        if request.user.is_superuser:
            return True
        return hasattr(request.user, 'profile') and request.user.profile.role in ['admin', 'manager', 'editor']

    def has_change_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return hasattr(request.user, 'profile') and request.user.profile.role in ['admin', 'manager', 'editor']

    def has_delete_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return hasattr(request.user, 'profile') and request.user.profile.role in ['admin', 'manager', 'editor']

    def get_readonly_fields(self, request, obj=None):
        if not request.user.is_superuser and hasattr(request.user, 'profile'):
            if request.user.profile.role == 'volunteer':
                return [field.name for field in self.model._meta.fields]
        return []

admin.site.register(Article, ArticleAdmin)