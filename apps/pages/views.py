from django.shortcuts import render

from django.shortcuts import render
from .models import HomePage, AboutPage

def home_page_view(request):
    """
    Renders the homepage.
    """
    home_page_data = HomePage.objects.first()
    context = {
        'home_page': home_page_data,
    }
    return render(request, 'pages/home.html', context)

def about_page_view(request):
    """
    Renders the about page.
    """
    about_page_data = AboutPage.objects.first()
    context = {
        'about_page': about_page_data,
    }
    return render(request, 'pages/about.html', context)


