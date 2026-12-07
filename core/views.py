from django.views.generic import TemplateView
from catalog.models import Book, Author
from readers.models import Reader, Loan


class IndexView(TemplateView):
    template_name = 'core/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'total_books': Book.objects.count(),
            'total_authors': Author.objects.count(),
            'total_readers': Reader.objects.count(),
            'active_loans': Loan.objects.filter(status=Loan.Status.ISSUED).count(),
        })
        return context