from django.views.generic import CreateView
from django.urls import reverse_lazy

from .models import Reader
from .forms import ReaderForm


class ReaderCreateView(CreateView):
    model = Reader
    form_class = ReaderForm
    template_name = 'readers/reader_form.html'
    success_url = reverse_lazy('core:index')