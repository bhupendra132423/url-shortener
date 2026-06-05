from django.shortcuts import get_object_or_404
from django.db import models
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import HttpResponseRedirect
from django.core.cache import cache
from .models import URL

class ShortenURL(APIView):
    def post(self, request):
        original_url = request.data.get('original_url')
        if not original_url:
            return Response(
                {'error': 'original_url is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        short_code = URL.generate_short_code()
        url = URL.objects.create(
            original_url=original_url,
            short_code=short_code
        )
        # Redis mein cache karo
        cache.set(short_code, original_url, timeout=86400)
        return Response({
            'original_url': url.original_url,
            'short_url': f'http://localhost:8000/{short_code}',
            'short_code': short_code
        }, status=status.HTTP_201_CREATED)

class RedirectURL(APIView):
    def get(self, request, short_code):
        # Pehle Redis mein dhundho
        original_url = cache.get(short_code)
        if not original_url:
            # Redis mein nahi mila to database mein dhundho
            url = get_object_or_404(URL, short_code=short_code)
            original_url = url.original_url
            cache.set(short_code, original_url, timeout=86400)
        # Click count badhao
        URL.objects.filter(short_code=short_code).update(
            click_count=models.F('click_count') + 1
        )
        return HttpResponseRedirect(original_url)

class URLStats(APIView):
    def get(self, request, short_code):
        url = get_object_or_404(URL, short_code=short_code)
        return Response({
            'original_url': url.original_url,
            'short_code': url.short_code,
            'click_count': url.click_count,
            'created_at': url.created_at
        })