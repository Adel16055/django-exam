from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator, MaxValueValidator


class TimeStampedModel(models.Model):

    created_at = models.DateTimeField(_('дата создания'), auto_now_add=True)
    updated_at = models.DateTimeField(_('дата обновления'), auto_now=True)

    class Meta:
        abstract = True


class Restaurant(TimeStampedModel):

    name = models.CharField(
        _('название ресторана'),
        max_length=255,
        help_text=_('Введите название ресторана')
    )
    address = models.TextField(
        _('адрес и контактная информация'),
        help_text=_('Введите адрес и контактные данные')
    )
    description = models.TextField(
        _('описание ресторана'),
        blank=True,
        null=True,
        help_text=_('Дополнительное описание ресторана')
    )
    logo = models.ImageField(
        _('логотип'),
        upload_to='restaurant_logos/',
        blank=True,
        null=True,
        help_text=_('Загрузите логотип ресторана')
    )

    class Meta:
        verbose_name = _('ресторан')
        verbose_name_plural = _('рестораны')
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Dish(TimeStampedModel):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='dishes',
        verbose_name=_('ресторан')
    )
    name = models.CharField(
        _('название блюда'),
        max_length=255,
        help_text=_('Введите название блюда')
    )
    price = models.DecimalField(
        _('цена'),
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text=_('Цена в рублях')
    )
    description = models.TextField(
        _('описание блюда'),
        blank=True,
        null=True,
        help_text=_('Дополнительное описание блюда')
    )
    image = models.ImageField(
        _('изображение блюда'),
        upload_to='dish_images/',
        blank=True,
        null=True,
        help_text=_('Загрузите изображение блюда')
    )

    class Meta:
        verbose_name = _('блюдо')
        verbose_name_plural = _('блюда')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.restaurant.name})"


class Review(TimeStampedModel):
    """Модель отзыва"""
    dish = models.ForeignKey(
        Dish,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name=_('блюдо')
    )
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE,
        verbose_name=_('пользователь')
    )
    rating = models.IntegerField(
        _('рейтинг'),
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text=_('Оценка от 1 до 5')
    )
    comment = models.TextField(
        _('комментарий'),
        blank=True,
        null=True,
        help_text=_('Ваш отзыв о блюде')
    )

    class Meta:
        verbose_name = _('отзыв')
        verbose_name_plural = _('отзывы')
        ordering = ['-created_at']
        unique_together = ['dish', 'user']

    def __str__(self):
        return f"Отзыв на {self.dish.name} от {self.user.username}"
