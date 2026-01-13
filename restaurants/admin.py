from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Restaurant, Dish, Review


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name', 'address', 'description')
    fieldsets = (
        (_('Основная информация'), {
            'fields': ('name', 'address', 'description')
        }),
        (_('Логотип'), {
            'fields': ('logo',),
            'classes': ('collapse',)
        }),
        (_('Временные метки'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'price', 'created_at')
    list_filter = ('restaurant', 'created_at')
    search_fields = ('name', 'description', 'restaurant__name')
    list_select_related = ('restaurant',)
    fieldsets = (
        (_('Основная информация'), {
            'fields': ('restaurant', 'name', 'price')
        }),
        (_('Дополнительно'), {
            'fields': ('description', 'image'),
            'classes': ('collapse',)
        }),
        (_('Временные метки'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('dish', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at', 'dish__restaurant')
    search_fields = ('comment', 'dish__name', 'user__username')
    list_select_related = ('dish', 'user')
    fieldsets = (
        (_('Основная информация'), {
            'fields': ('dish', 'user', 'rating')
        }),
        (_('Комментарий'), {
            'fields': ('comment',),
            'classes': ('collapse',)
        }),
        (_('Временные метки'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ('created_at', 'updated_at')


admin.site.site_header = _('Администрирование ресторанов')
admin.site.site_title = _('Система ресторанов')
admin.site.index_title = _('Панель управления')
