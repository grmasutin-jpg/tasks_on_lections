from django.shortcuts import render


def book_detail(request):
    """Отображает информацию о книге."""
    book = {
        "title": "Война и мир",
        "author": "Лев Толстой",
        "year": 1869,
        "genre": "Роман",
        "price": 1499.5,
        "description": "Роман о жизни русского общества "
                       "в эпоху Наполеоновских войн.",
    }

    context = {"book": book}

    return render(request, "catalog/book_detail.html", context)