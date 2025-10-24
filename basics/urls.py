from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.HelloView.as_view(), name='hello'),
    path('hello/<str:ism>/', views.HelloViewName.as_view(), name='hello_name'),
    path('home/', views.HomePageView.as_view(), name='home'),
    path('books/', views.BookListView.as_view(), name='book_list'),
]
