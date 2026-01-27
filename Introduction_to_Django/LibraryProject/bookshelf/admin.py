from django.contrib import admin
from .models import Book
# Register your models here.

#admin.site.register(Book)
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    # Visible columns in the list page
    list_display = ('title', 'author', 'published_date', 'publication_year')
    # Right-side filters
    list_filter = ('published_date',)
    # Search box (uses icontains for CharFields by default)
    search_fields = ('title', 'author')
    # Optional: default sorting (ascending by title)
    ordering = ('title',)
    # Optional: number of records per page
    list_per_page = 25
