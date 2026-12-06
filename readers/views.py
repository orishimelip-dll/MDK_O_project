from django.shortcuts import render, redirect
from .forms import ReaderForm


def reader_create(request):
    if request.method == 'POST':
        form = ReaderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('core:index')
    else:
        form = ReaderForm()

    return render(request, 'readers/reader_form.html', {'form': form})