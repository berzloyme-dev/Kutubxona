from django.urls import path
from main.views import *

urlpatterns = [
    path('', home_view),

    # Students
    path('students/', student_view),
    path('students/<int:student_id>/', student_details_view),

    # Authors
    path('authors/', author_view),
    path('authors/<int:pk>/', author_detail_view),

    # Books
    path('books/', books_view),
    path('books/<int:pk>/', book_detail_view),

    # Records
    path('records/', records_view),
    path('record/<int:pk>/', record_detail_view),
    path('records/bitiruvchi/', graduate_records_view),
    path('records/latest3/', latest3_records_view),

    # Extra tasks
    path('authors/alive/', alive_authors_view),
    path('books/top3/', top3_books_view),
    path('authors/top3/', top3_authors_view),
    path('alive-authors/books/', alive_authors_books_view),
    path('books/badiiy/', badiiy_books_view),
    path('authors/eldest3/', eldest3_authors_view),
    path('authors/books-under10/', authors_books_under10),
]
