from django.db import models
from django.conf import settings
from catalog.models import Yarn


class Order(models.Model):
    # Статусы заказа
    STATUS_CHOICES = [
        ('new', 'Новый'),
        ('processing', 'В обработке'),
        ('completed', 'Выполнен'),
        ('cancelled', 'Отменён'),
    ]

    # Способы доставки
    DELIVERY_CHOICES = [
        ('pickup', 'Самовывоз'),
        ('courier', 'Доставка курьером'),
    ]

    # Способы оплаты
    PAYMENT_CHOICES = [
        ('cash', 'Наличными при получении'),
        ('card_online', 'Банковской картой онлайн'),
        ('card_courier', 'Картой курьеру'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Пользователь'
    )

    full_name = models.CharField(max_length=200, verbose_name='ФИО')
    phone = models.CharField(max_length=20, verbose_name='Телефон')
    email = models.EmailField(blank=True, null=True, verbose_name='Email')

    # Адрес (только для доставки курьером)
    address = models.TextField(blank=True, null=True, verbose_name='Адрес доставки')

    # Способ доставки
    delivery_method = models.CharField(
        max_length=20,
        choices=DELIVERY_CHOICES,
        default='pickup',
        verbose_name='Способ доставки'
    )

    # Способ оплаты
    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES,
        default='cash',
        verbose_name='Способ оплаты'
    )

    comment = models.TextField(blank=True, verbose_name='Комментарий')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name='Статус')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата заказа')
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='Сумма')

    def __str__(self):
        return f'Заказ #{self.id} - {self.full_name}'

    class Meta:
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='Заказ')
    yarn = models.ForeignKey(Yarn, on_delete=models.CASCADE, verbose_name='Товар')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена')
    quantity = models.IntegerField(verbose_name='Количество')

    def __str__(self):
        return f'{self.yarn.name} x {self.quantity}'

    class Meta:
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказов'