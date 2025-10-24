from datetime import datetime
from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from django.views.generic import TemplateView, ListView
from .models import Book


# Create your views here.

class HelloView(View):
    def get(self, request):
        return HttpResponse("Hello from Class-Based View")


class HelloViewName(View):
    def get(self, request, ism):
        return HttpResponse(f"Hello {ism}")


class HomePageView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context =  super().get_context_data(**kwargs)
        context['page_title'] = 'Welcome Home'
        context['time'] = datetime.now()
        return context
    

class BookListView(ListView):
   model = Book 
   template_name = 'book_list.html'
   context_object_name = 'books'
   ordering = ['published_date']
   
   def get_context_data(self, **kwargs):
       context =  super().get_context_data(**kwargs)
       return context
   
   def get_queryset(self):
        queryset = super().get_queryset()
        author = self.request.GET.get('author')
        if author:
            queryset = queryset.filter(author__iexact=author)
        return queryset