from django.urls import path
from . import views

app_name = 'readers'

urlpatterns = [
    path('create/', views.reader_create, name='create'),
]