from django.contrib import messages
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Book
from .forms import BookForm, BookFilterForm


class BookListView(ListView):
    model = Book
    template_name = 'catalog/book_list.html'
    context_object_name = 'books'
    paginate_by = 9

    def get_queryset(self):
        qs = super().get_queryset().select_related('author')

        #1 текстовый поиск (название или ISBN)
        q = self.request.GET.get('q', '').strip()
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(isbn__icontains=q))

        #2 фильтр по автору (FK)
        author_id = self.request.GET.get('author', '').strip()
        if author_id.isdigit():
            qs = qs.filter(author_id=int(author_id))

        #3 фильтр по жанру
        genre = self.request.GET.get('genre', '').strip()
        if genre:
            qs = qs.filter(genre__icontains=genre)

        #4 диапазон годов
        year_from = self.request.GET.get('year_from', '').strip()
        if year_from.isdigit():
            qs = qs.filter(publication_year__gte=int(year_from))

        year_to = self.request.GET.get('year_to', '').strip()
        if year_to.isdigit():
            qs = qs.filter(publication_year__lte=int(year_to))

        #5 булев фильтр
        if self.request.GET.get('is_active') in ('1', 'on', 'true'):
            qs = qs.filter(is_active=True)

        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Форма привязана к текущим GET-параметрам
        context['filter_form'] = BookFilterForm(self.request.GET or None)

        # Query-строка без page — для ссылок пагинации
        get_copy = self.request.GET.copy()
        get_copy.pop('page', None)
        context['querystring'] = get_copy.urlencode()

        return context


class BookDetailView(DetailView):
    model = Book
    template_name = 'catalog/book_detail.html'
    context_object_name = 'book'

    def get_queryset(self):
        return (
            super().get_queryset()
            .select_related('author')
            .prefetch_related('loans__reader')
        )


class BookCreateView(CreateView):
    model = Book
    form_class = BookForm
    template_name = 'catalog/book_form.html'

    def get_success_url(self):
        messages.success(self.request, f'Книга «{self.object.title}» добавлена.')
        return reverse_lazy('catalog:book_detail', kwargs={'pk': self.object.pk})

    def form_invalid(self, form):
        messages.error(self.request, 'Проверьте правильность заполнения формы.')
        return super().form_invalid(form)


class BookUpdateView(UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'catalog/book_form.html'

    def get_success_url(self):
        messages.success(self.request, f'Изменения в книге «{self.object.title}» сохранены.')
        return reverse_lazy('catalog:book_detail', kwargs={'pk': self.object.pk})


class BookDeleteView(DeleteView):
    model = Book
    template_name = 'catalog/book_confirm_delete.html'
    success_url = reverse_lazy('catalog:book_list')

    def form_valid(self, form):
        title = self.object.title
        response = super().form_valid(form)
        messages.success(self.request, f'Книга «{title}» удалена.')
        return response