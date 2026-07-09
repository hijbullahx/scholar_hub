from django.shortcuts import render
from .models import Publication

def publication_list_view(request):
    """
    Renders the publication list page.
    """
    publications = Publication.objects.all()
    context = {
        'publications': publications,
    }
    return render(request, 'publications/publication_list.html', context)
