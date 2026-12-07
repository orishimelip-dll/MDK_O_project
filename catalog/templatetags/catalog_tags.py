from datetime import date

from django import template
from django.db.models import Count, Avg

from catalog.models import Book, Author

register = template.Library()


@register.simple_tag
def total_books():
    return Book.objects.count()


@register.simple_tag
def average_publication_year():
    result = Book.objects.aggregate(avg=Avg('publication_year'))
    return round(result['avg'] or 0)


@register.inclusion_tag('catalog/tags/popular_books.html')
def show_popular_books(count=5):
    books = (
        Book.objects
        .annotate(loans_count=Count('loans'))
        .select_related('author')
        .order_by('-loans_count', 'title')[:count]
    )
    return {'books': books}


@register.filter
def isbn_format(value):
    if not value:
        return ''
    s = str(value).replace('-', '').replace(' ', '')
    if len(s) == 13:
        return f'{s[:3]}-{s[3]}-{s[4:6]}-{s[6:12]}-{s[12:]}'
    return value


@register.filter
def age_label(year):
    try:
        age = date.today().year - int(year)
    except (ValueError, TypeError):
        return ''
    if age <= 5:
        return 'Новинка'
    if age <= 30:
        return 'Современная'
    return 'Классика'