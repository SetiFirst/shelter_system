from django.db import models
from django.contrib.auth.models import User
from django_ckeditor_5.fields import CKEditor5Field

class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    content = CKEditor5Field(config_name='extends', verbose_name="Содержание")
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Автор"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Создано"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Обновлено"
    )
    is_published = models.BooleanField(
        default=False,
        verbose_name="Опубликовано"
    )
    publication_date = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name="Дата публикации"
    )

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"
        ordering = ['-created_at']

    def __str__(self):
        return self.title