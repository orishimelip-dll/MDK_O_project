from django.db import models
from django.utils import timezone


class Author(models.Model):
    name = models.CharField('Имя', max_length=200)
    birth_year = models.PositiveSmallIntegerField('Год рождения', null=True, blank=True)
    citizenship = models.CharField('Гражданство', max_length=100, blank=True, default='')

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'
        ordering = ['name']

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField('Название', max_length=250)
    publication_year = models.PositiveSmallIntegerField('Год издания')
    isbn = models.CharField('ISBN', max_length=20, unique=True)
    genre = models.CharField('Жанр', max_length=100)

    author = models.ForeignKey(
        Author,
        on_delete=models.PROTECT,
        related_name='books',
        verbose_name='Автор',
    )
    readers = models.ManyToManyField(
        'readers.Reader',
        through='readers.Loan',
        related_name='books',
        blank=True,
        verbose_name='Читатели',
    )

    is_active = models.BooleanField('Активна', default=True)
    created_at = models.DateTimeField('Добавлена', auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField('Обновлена', auto_now=True, null=True, blank=True)

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
        ordering = ['title']

    def __str__(self):
        return f'{self.title} ({self.publication_year})'

    @property
    def is_available(self):
        if not self.is_active:
            return False
        return not self.loans.filter(status__in=['issued', 'overdue']).exists()