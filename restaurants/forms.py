from django import forms
from django.utils.translation import gettext_lazy as _
from .models import Restaurant, Dish, Review


class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ['name', 'address', 'description', 'logo']
        labels = {
            'name': _('Название ресторана'),
            'address': _('Адрес и контакты'),
            'description': _('Описание'),
            'logo': _('Логотип'),
        }
        help_texts = {
            'name': _('Введите полное название ресторана'),
            'address': _('Укажите адрес и контактную информацию'),
            'description': _('Необязательное поле для описания'),
            'logo': _('Загрузите логотип ресторана'),
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }


class DishForm(forms.ModelForm):
    class Meta:
        model = Dish
        fields = ['restaurant', 'name', 'price', 'description', 'image']
        labels = {
            'restaurant': _('Ресторан'),
            'name': _('Название блюда'),
            'price': _('Цена (руб.)'),
            'description': _('Описание блюда'),
            'image': _('Изображение'),
        }
        help_texts = {
            'name': _('Введите название блюда'),
            'price': _('Укажите цену в рублях'),
            'description': _('Необязательное описание блюда'),
            'image': _('Загрузите фото блюда'),
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'price': forms.NumberInput(attrs={'step': '0.01'}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['dish', 'rating', 'comment']
        labels = {
            'dish': _('Блюдо'),
            'rating': _('Оценка'),
            'comment': _('Комментарий'),
        }
        help_texts = {
            'rating': _('Оцените блюдо от 1 до 5'),
            'comment': _('Оставьте ваш отзыв'),
        }
        widgets = {
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5}),
            'comment': forms.Textarea(attrs={'rows': 4}),
        }
