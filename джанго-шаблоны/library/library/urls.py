from django.contrib import admin
from django.urls import path

from catalog.views import book_detail
from dogs.views import dogs_view

urlpatterns = [
    path("", book_detail, name="book_detail"),
    path("admin/", admin.site.urls),
    path("dogs/", dogs_view, name="dogs"),
]