from django.contrib import admin
from django.urls import path, include  # Добавим include
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
    <html>
    <head><title>Главная</title></head>
    <body style="padding: 20px; font-family: Arial;">
        <h1 style="color: green;">✅ Система работает!</h1>
        <p><a href="/admin/">Админка</a></p>
        <p><a href="/restaurants/">Список ресторанов</a></p>
    </body>
    </html>
    """)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('restaurants/', include('restaurants.urls')),
]
