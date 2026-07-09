from django.db import models
from core.models import TimeStampedModel

class HomePage(TimeStampedModel):
    """
    Model to store the content of the homepage.
    There should only be one instance of this model.
    """
    # Hero Section
    name = models.CharField(max_length=255, verbose_name="Full Name")
    academic_title = models.CharField(max_length=255, verbose_name="Academic Title")
    department = models.CharField(max_length=255, verbose_name="Department")
    university = models.CharField(max_length=255, verbose_name="University")
    faculty_photo = models.ImageField(upload_to='pages/homepage/', verbose_name="Faculty Photo")
    research_interests = models.TextField(verbose_name="Research Interests")
    short_introduction = models.TextField(verbose_name="Short Introduction")

    # Statistics
    years_teaching = models.PositiveIntegerField(verbose_name="Years Teaching")
    research_papers = models.PositiveIntegerField(verbose_name="Research Papers")
    projects = models.PositiveIntegerField(verbose_name="Projects")
    students_supervised = models.PositiveIntegerField(verbose_name="Students Supervised")
    awards = models.PositiveIntegerField(verbose_name="Awards")

    class Meta:
        verbose_name = "Home Page"
        verbose_name_plural = "Home Pages"

    def __str__(self):
        return self.name

class AboutPage(TimeStampedModel):
    """
    Model to store the content of the About page.
    There should only be one instance of this model.
    """
    professional_biography = models.TextField(verbose_name="Professional Biography")
    academic_journey = models.TextField(verbose_name="Academic Journey")
    education_timeline = models.TextField(verbose_name="Education Timeline", help_text="Use Markdown for formatting.")
    career_timeline = models.TextField(verbose_name="Career Timeline", help_text="Use Markdown for formatting.")
    teaching_philosophy = models.TextField(verbose_name="Teaching Philosophy")
    research_philosophy = models.TextField(verbose_name="Research Philosophy")
    professional_memberships = models.TextField(verbose_name="Professional Memberships", help_text="Use Markdown for formatting.")
    languages = models.TextField(verbose_name="Languages")
    skills = models.TextField(verbose_name="Skills")
    cv_file = models.FileField(upload_to='pages/about/', verbose_name="CV File")

    class Meta:
        verbose_name = "About Page"
        verbose_name_plural = "About Pages"

    def __str__(self):
        return "About Page Content"
