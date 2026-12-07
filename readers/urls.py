from django.urls import path
from .views import ReaderCreateView

app_name = 'readers'

urlpatterns = [
    path('create/', ReaderCreateView.as_view(), name='create'),
]