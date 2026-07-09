from django.db import models

from django.db import models
from django.utils import timezone
from core.models import TimeStampedModel

class Publication(TimeStampedModel):
    """
    Model for an academic publication.
    """
    PUBLICATION_TYPE_CHOICES = [
        ('journal', 'Journal'),
        ('conference', 'Conference'),
        ('book_chapter', 'Book Chapter'),
        ('patent', 'Patent'),
    ]

    title = models.CharField(max_length=500, verbose_name="Title")
    authors = models.CharField(max_length=1000, verbose_name="Authors", default="")
    publication_date = models.DateField(verbose_name="Publication Date", default=timezone.now)
    publication_type = models.CharField(max_length=20, choices=PUBLICATION_TYPE_CHOICES, default='journal')
    
    # Fields for different publication types
    journal_name = models.CharField(max_length=255, verbose_name="Journal Name", blank=True)
    conference_name = models.CharField(max_length=255, verbose_name="Conference Name", blank=True)
    book_title = models.CharField(max_length=255, verbose_name="Book Title", blank=True)
    patent_number = models.CharField(max_length=100, verbose_name="Patent Number", blank=True)

    volume = models.CharField(max_length=50, blank=True, verbose_name="Volume")
    issue = models.CharField(max_length=50, blank=True, verbose_name="Issue")
    pages = models.CharField(max_length=50, blank=True, verbose_name="Pages")
    doi = models.CharField(max_length=100, blank=True, verbose_name="DOI")
    
    abstract = models.TextField(verbose_name="Abstract", blank=True)
    keywords = models.CharField(max_length=500, verbose_name="Keywords", blank=True, help_text="Comma-separated keywords")
    
    pdf_file = models.FileField(upload_to='publications/pdfs/', verbose_name="PDF File", blank=True, null=True)
    bibtex = models.TextField(verbose_name="BibTeX", blank=True)

    class Meta:
        ordering = ['-publication_date']
        verbose_name = "Publication"
        verbose_name_plural = "Publications"

    def __str__(self):
        return self.title


