from django.db.models import Q, query
from django.shortcuts import render, redirect

from .forms import BookForm
from .models import Book

# Create your views here.

def get_books(request):
    books = Book.objects.all()
    books = Book.objects.all().order_by('-created_at')
    books_order = Book.objects.all().order_by('-price')
    search_title=Book.objects.filter(title__icontains='bjk')
    aralash = Book.objects.filter(Q(price__gt=1200000) | Q(author__icontains='Tolstoy')).order_by('-price')
    books=Book.objects.values('id','title')
    books = Book.objects.values_list('id', 'title')
    books = Book.objects.only('title','price')
    count_pr=Book.objects.all().count()





    print('salom')
    context = {
        'books': books,
        'count_pr': count_pr
    }

    return render(request, 'book/list.html',context)

def create_books(request,):
    book = Book.objects.all()
    title = request.POST.get('title')
    author = request.POST.get('author')
    price = request.POST.get('price')
    quantity = request.POST.get('quantity')
    image = request.FILES.get('image')
    if title and author and price and quantity:
        Book.objects.create(
            title=title,
            author=author,
            price=price,
            quantity=quantity,
            image=image
        )
        return redirect('list')
    form = BookForm(request.POST)
    return render(request, 'book/create.html',{'form':form})

def book_detail(request,pk):
    book = Book.objects.get(pk=pk)
    context = {
    }



def search(request):
    query = request.GET.get("q")

    results = []

    if query:
        results = Book.objects.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query)
        )

    return render(request, "search.html", {
        "query": query,
        "results": results
    })





