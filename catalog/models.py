from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    slug = models.SlugField(unique=True, verbose_name='URL')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Yarn(models.Model):
    COMPOSITION_CHOICES = [
        ('wool', 'Шерсть'),
        ('cotton', 'Хлопок'),
        ('acrylic', 'Акрил'),
        ('mixed', 'Смесовая'),
    ]

    name = models.CharField(max_length=200, verbose_name='Название')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория')
    composition = models.CharField(max_length=20, choices=COMPOSITION_CHOICES, verbose_name='Состав')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    yardage = models.IntegerField(verbose_name='Метраж (м/100г)', default=250)
    weight = models.IntegerField(verbose_name='Вес (г)', default=100)
    color = models.CharField(max_length=50, verbose_name='Цвет')
    description = models.TextField(blank=True, verbose_name='Описание')
    in_stock = models.BooleanField(default=True, verbose_name='В наличии')
    image = models.ImageField(upload_to='yarns/', blank=True, null=True, verbose_name='Фото')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Пряжа'
        verbose_name_plural = 'Пряжа'
