from django.urls import path
from . import views

app_name = 'publications'

urlpatterns = [
    path('', views.publication_list_view, name='publication_list'),
]
