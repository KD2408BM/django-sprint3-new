"""Представления приложения pages."""
from django.shortcuts import render


def about(request):
    """Показать страницу «О проекте»."""
    return render(request, 'pages/about.html')


def rules(request):
    """Показать страницу «Правила»."""
    return render(request, 'pages/rules.html')
