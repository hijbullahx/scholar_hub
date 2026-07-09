from django.db import models

from django.db import models
from core.models import TimeStampedModel

class Publication(TimeStampedModel):
    """
    Model for an academic publication.
    """
    title = models.CharField(max_length=255, verbose_name="Title")

    def __str__(self):
        return self.title

