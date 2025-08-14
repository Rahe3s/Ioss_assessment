from django.urls import path
from .views import index, redirect_short_url

urlpatterns = [
    path('', index, name='shortener_index'),          # /shortener/
    path('<str:short_code>/', redirect_short_url, name='redirect_short_url'),  # /shortener/<code>
]
