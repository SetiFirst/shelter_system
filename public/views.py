from django.shortcuts import render, get_object_or_404
from animals.models import Animal
from blog.models import Article

def index(request):
    """Главная страница со списком животных и последними статьями"""
    animals = Animal.objects.filter(is_visible=True).order_by('-arrival_date')[:8]
    articles = Article.objects.filter(is_published=True).order_by('-publication_date')[:4]
    context = {
        'animals': animals,
        'articles': articles,
    }
    return render(request, 'public/index.html', context)

def animal_detail(request, pk):
    """Страница одного животного (только видимого для публики)"""
    animal = get_object_or_404(Animal, pk=pk, is_visible=True)
    return render(request, 'public/animal_detail.html', {'animal': animal})

def article_detail(request, pk):
    """Страница статьи (только опубликованной)"""
    article = get_object_or_404(Article, pk=pk, is_published=True)
    return render(request, 'public/article_detail.html', {'article': article})