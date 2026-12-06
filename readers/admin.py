from django.contrib import admin
from .models import Reader, Loan


@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'ticket_number', 'phone')
    search_fields = ('full_name', 'ticket_number', 'phone')


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('book', 'reader', 'issue_date', 'return_date', 'status')
    list_filter = ('status',)
    search_fields = ('book__title', 'reader__full_name')
    list_select_related = ('book', 'reader')
