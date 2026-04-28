from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('animals/<int:pk>/', views.animal_detail, name='animal_detail'),
    path('articles/<int:pk>/', views.article_detail, name='article_detail'),
]