from django.contrib import admin
from django.utils import timezone
from .models import Reader, Loan


@admin.register(Reader)
class ReaderAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'ticket_number', 'phone', 'loans_count')
    search_fields = ('full_name', 'ticket_number', 'phone')
    ordering = ('full_name',)

    @admin.display(description='Выдач')
    def loans_count(self, obj):
        return obj.loans.count()


@admin.action(description='Отметить выбранные выдачи как возвращённые')
def mark_returned(modeladmin, request, queryset):
    updated = queryset.update(status=Loan.Status.RETURNED, return_date=timezone.now().date())
    modeladmin.message_user(request, f'Возвращено: {updated}')


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('book', 'reader', 'issue_date', 'return_date', 'status')
    list_filter = ('status', 'issue_date')
    search_fields = ('book__title', 'reader__full_name')
    list_select_related = ('book', 'reader')
    autocomplete_fields = ('book', 'reader')
    date_hierarchy = 'issue_date'
    actions = (mark_returned,)
    ordering = ('-issue_date',)