from django.urls import path
from . import views

urlpatterns = [
    path('', views.index),
    path('sign_in_up', views.sign_in_up_meth),
    path('books', views.books_meth),
    path('books/<int:id>', views.book_details_meth),
    path('books/un_favorite/<int:book_id>/<int:user_id>', views.un_favorite_meth),
    path('books/add_to_favorites/<int:book_id>/<int:user_id>/<str:source>', views.add_to_favorites_meth),
    path('book/update', views.update_book_meth),
    path('book/delete', views.delete_book_meth),
    path('logout', views.logout_meth),
]
