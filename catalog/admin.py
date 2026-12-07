from django.contrib import admin
from .models import Author, Book


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'birth_year', 'citizenship', 'books_count')
    list_filter = ('citizenship',)
    search_fields = ('name', 'citizenship')
    ordering = ('name',)

    @admin.display(description='Книг')
    def books_count(self, obj):
        return obj.books.count()


@admin.action(description='Отметить выбранные книги как активные')
def make_active(modeladmin, request, queryset):
    updated = queryset.update(is_active=True)
    modeladmin.message_user(request, f'Активировано книг: {updated}')


@admin.action(description='Отметить выбранные книги как неактивные')
def make_inactive(modeladmin, request, queryset):
    updated = queryset.update(is_active=False)
    modeladmin.message_user(request, f'Деактивировано книг: {updated}')


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author_name', 'publication_year', 'genre', 'is_active')
    list_display_links = ('title',)
    list_filter = ('is_active', 'genre', 'author')
    search_fields = ('title', 'isbn', 'author__name')
    ordering = ('-publication_year', 'title')
    list_select_related = ('author',)
    autocomplete_fields = ('author',)
    readonly_fields = ('created_at', 'updated_at')
    actions = (make_active, make_inactive)

    fieldsets = (
        ('Основное', {
            'fields': ('title', 'author', 'genre'),
        }),
        ('Издание', {
            'fields': ('publication_year', 'isbn'),
        }),
        ('Статус', {
            'fields': ('is_active',),
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    @admin.display(description='Автор', ordering='author__name')
    def author_name(self, obj):
        return obj.author.name