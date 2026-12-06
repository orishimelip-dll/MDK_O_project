from django.shortcuts import render, get_object_or_404
from .models import Book


def book_list(request):
    books = Book.objects.select_related('author').all()
    return render(request, 'catalog/book_list.html', {'books': books})


def book_detail(request, pk):
    book = get_object_or_404(
        Book.objects.select_related('author'),
        pk=pk,
    )
    return render(request, 'catalog/book_detail.html', {'book': book})


def book_search(request):
    q = request.GET.get('q', '').strip()
    books = Book.objects.select_related('author').all()

    if q:
        books = books.filter(title__icontains=q)

    return render(
        request,
        'catalog/book_list.html',
        {'books': books, 'q': q},
    )