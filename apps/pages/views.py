from django.shortcuts import render

from django.shortcuts import render
from .models import HomePage, AboutPage
from publications.models import Publication

def home_page_view(request):
    """
    Renders the homepage.
    """
    home_page_data = HomePage.objects.first()
    latest_publication = Publication.objects.order_by('-publication_date').first()
    context = {
        'home_page': home_page_data,
        'latest_publication': latest_publication,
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


