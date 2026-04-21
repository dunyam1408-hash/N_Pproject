from django.urls import path
from .views import get_books, create_books, search

urlpatterns = [
    path('',get_books,name='list'),
    path('create/',create_books,name='create'),
    path("search/", search, name="search"),
]
