from django.db import models

from django.db import models
from core.models import TimeStampedModel
from projects.models import Project
from publications.models import Publication

class ResearchArea(TimeStampedModel):
    """
    Model for a research area.
    """
    title = models.CharField(max_length=255, verbose_name="Title")
    description = models.TextField(verbose_name="Description")
    image = models.ImageField(upload_to='research/areas/', verbose_name="Image")
    projects = models.ManyToManyField(Project, blank=True, related_name="research_areas")
    publications = models.ManyToManyField(Publication, blank=True, related_name="research_areas")

    class Meta:
        verbose_name = "Research Area"
        verbose_name_plural = "Research Areas"

    def __str__(self):
        return self.title

