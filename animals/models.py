from django.db import models

class Animal(models.Model):
    STATUS_CHOICES = [
        ('looking', 'Ищет дом'),
        ('adopted', 'Нашёл дом'),
        ('foster', 'На передержке'),
    ]

    SPECIES_CHOICES = [
        ('dog', 'Собака'),
        ('cat', 'Кошка'),
        ('other', 'Другое'),
    ]

    name = models.CharField(max_length=100, verbose_name="Кличка")
    species = models.CharField(
        max_length=20,
        choices=SPECIES_CHOICES,
        default='dog',
        verbose_name="Вид"
    )
    breed = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Порода"
    )
    description = models.TextField(verbose_name="Описание")
    photo = models.ImageField(
        upload_to='animals/',
        verbose_name="Фото",
        help_text="Загрузите главное фото животного"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='looking',
        verbose_name="Статус"
    )
    arrival_date = models.DateField(
        verbose_name="Дата поступления",
        help_text="Когда животное попало в приют"
    )
    is_visible = models.BooleanField(
        default=True,
        verbose_name="Показывать на сайте"
    )

    class Meta:
        verbose_name = "Животное"
        verbose_name_plural = "Животные"
        ordering = ['-arrival_date']

    def __str__(self):
        return f"{self.name} ({self.get_species_display()})"