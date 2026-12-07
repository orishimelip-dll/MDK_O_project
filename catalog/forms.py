from datetime import date

from django import forms
from django.core.exceptions import ValidationError

from .models import Book, Author


#GET-форма фильтрации
class BookFilterForm(forms.Form):
    q = forms.CharField(
        label='Поиск',
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Название или ISBN',
        }),
    )
    author = forms.ModelChoiceField(
        label='Автор',
        queryset=Author.objects.all(),
        required=False,
        empty_label='--все авторы--',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    genre = forms.CharField(
        label='Жанр',
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'}),
    )
    year_from = forms.IntegerField(
        label='Год с',
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
    )
    year_to = forms.IntegerField(
        label='Год по',
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
    )
    is_active = forms.BooleanField(
        label='Только активные',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
    )


#POST-форма создания/редактирования
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'genre', 'publication_year', 'isbn', 'is_active']
        labels = {
            'title': 'Название',
            'author': 'Автор',
            'genre': 'Жанр',
            'publication_year': 'Год издания',
            'isbn': 'ISBN',
            'is_active': 'Активна',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.Select(attrs={'class': 'form-select'}),
            'genre': forms.TextInput(attrs={'class': 'form-control'}),
            'publication_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    #валидация одного поля
    def clean_publication_year(self):
        year = self.cleaned_data['publication_year']
        if year > date.today().year:
            raise ValidationError('Год издания не может быть в будущем.')
        if year < 1000:
            raise ValidationError('Год должен быть не раньше 1000.')
        return year

    def clean_isbn(self):
        isbn = self.cleaned_data['isbn'].replace('-', '').replace(' ', '')
        if not (len(isbn) == 10 or len(isbn) == 13):
            raise ValidationError('ISBN должен содержать 10 или 13 символов (без дефисов).')
        if not isbn.isdigit():
            raise ValidationError('ISBN может содержать только цифры.')
        return isbn

    #кросс-полевая валидация
    def clean(self):
        cleaned = super().clean()
        author = cleaned.get('author')
        year = cleaned.get('publication_year')
        if author and year and author.birth_year and year < author.birth_year:
            self.add_error(
                'publication_year',
                f'Год издания не может быть раньше года рождения автора ({author.birth_year}).',
            )
        return cleaned