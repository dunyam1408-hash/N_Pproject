from django.forms import ModelForm

from page.models import Book


class BookForm(ModelForm):
    class Meta:
        model = Book
        fields = [
            'title',
            'price',
            'quantity',
            'author',
            'image',
        ]