from django.db import models
from catalog.models import Book


class Reader(models.Model):
    full_name = models.CharField('ФИО', max_length=200)
    ticket_number = models.CharField('Номер билета', max_length=50, unique=True)
    phone = models.CharField('Телефон', max_length=30)
    address = models.TextField('Адрес', blank=True, default='')

    class Meta:
        verbose_name = 'Читатель'
        verbose_name_plural = 'Читатели'
        ordering = ['full_name']

    def __str__(self):
        return f'{self.full_name} ({self.ticket_number})'


class Loan(models.Model):
    class Status(models.TextChoices):
        ISSUED = 'issued', 'Выдана'
        RETURNED = 'returned', 'Возвращена'
        OVERDUE = 'overdue', 'Просрочена'

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='loans',
        verbose_name='Книга',
    )
    reader = models.ForeignKey(
        Reader,
        on_delete=models.CASCADE,
        related_name='loans',
        verbose_name='Читатель',
    )
    issue_date = models.DateField('Дата выдачи')
    return_date = models.DateField('Дата возврата', null=True, blank=True)
    status = models.CharField(
        'Статус',
        max_length=20,
        choices=Status.choices,
        default=Status.ISSUED,
    )

    class Meta:
        verbose_name = 'Выдача'
        verbose_name_plural = 'Выдачи'
        ordering = ['-issue_date']

    def __str__(self):
        return f'{self.book} → {self.reader} ({self.get_status_display()})'