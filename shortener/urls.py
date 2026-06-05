from django.urls import path
from .views import ShortenURL, RedirectURL, URLStats

urlpatterns = [
    path('shorten/', ShortenURL.as_view(), name='shorten-url'),
    path('stats/<str:short_code>/', URLStats.as_view(), name='url-stats'),
    path('<str:short_code>/', RedirectURL.as_view(), name='redirect-url'),
]