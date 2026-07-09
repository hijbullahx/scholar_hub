import copy
from django.contrib import admin
from .models import Publication

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('title', 'publication_type', 'publication_date', 'authors')
    list_filter = ('publication_type', 'publication_date')
    search_fields = ('title', 'authors', 'keywords')
    date_hierarchy = 'publication_date'
    ordering = ('-publication_date',)

    fieldsets = (
        (None, {
            'fields': ('title', 'authors', 'publication_date', 'publication_type')
        }),
        ('Publication Details', {
            'fields': ('journal_name', 'conference_name', 'book_title', 'patent_number', 'volume', 'issue', 'pages', 'doi')
        }),
        ('Content', {
            'fields': ('abstract', 'keywords', 'pdf_file', 'bibtex')
        }),
    )

    def get_fieldsets(self, request, obj=None):
        fieldsets = super().get_fieldsets(request, obj)
        fieldsets = copy.deepcopy(fieldsets)  # Use a deep copy to avoid modifying the class-level fieldsets

        if obj:
            if obj.publication_type == 'journal':
                self._hide_fields(fieldsets, ['conference_name', 'book_title', 'patent_number'])
            elif obj.publication_type == 'conference':
                self._hide_fields(fieldsets, ['journal_name', 'book_title', 'patent_number', 'volume', 'issue'])
            elif obj.publication_type == 'book_chapter':
                self._hide_fields(fieldsets, ['journal_name', 'conference_name', 'patent_number', 'volume', 'issue'])
            elif obj.publication_type == 'patent':
                self._hide_fields(fieldsets, ['journal_name', 'conference_name', 'book_title', 'volume', 'issue', 'pages'])
        return fieldsets

    def _hide_fields(self, fieldsets, fields_to_hide):
        for fieldset in fieldsets:
            if 'fields' in fieldset[1]:
                fieldset[1]['fields'] = [f for f in fieldset[1]['fields'] if f not in fields_to_hide]


