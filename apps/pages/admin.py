from django.contrib import admin

from django.contrib import admin
from .models import HomePage, AboutPage

@admin.register(HomePage)
class HomePageAdmin(admin.ModelAdmin):
    """
    Admin interface for the HomePage model.
    """
    pass

@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    """
    Admin interface for the AboutPage model.
    """
    pass


