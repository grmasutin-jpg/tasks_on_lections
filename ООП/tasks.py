"""Задачи 1–4: классы Book, Ebook и Printable."""

from abc import ABC, abstractmethod
from datetime import datetime


class Printable(ABC):
    @abstractmethod
    def print_info(self):
        pass


class Book(Printable):
    """Обычная книга."""

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def info(self):
        return f"{self.title}, {self.author}, {self.year} г."

    def __str__(self):
        return self.info()

    def __eq__(self, other):
        if not isinstance(other, Book):
            return False
        return self.title == other.title

    @property
    def age(self):
        return datetime.now().year - self.year

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Возраст не может быть отрицательным.")
        self.year = datetime.now().year - value

    @classmethod
    def from_string(cls, data):
        title, author, year = data.split(";")
        return cls(title, author, int(year))

    def print_info(self):
        print(self.info())


class Ebook(Book):
    """Электронная книга."""

    def __init__(self, title, author, year, format):
        super().__init__(title, author, year)
        self.format = format

    def info(self):
        return f"{super().info()}, формат: {self.format}"

    @classmethod
    def from_string(cls, data):
        title, author, year, format = data.split(";")
        return cls(title, author, int(year), format)


if __name__ == "__main__":
    book = Book("1984", "Оруэлл", 1949)
    ebook = Ebook("1984", "Оруэлл", 1949, "PDF")
    print(book.info())
    print(ebook.info())
    print(book == ebook)
    print(f"Возраст книги: {book.age}")
    book.age = 50
    print(book.year)
    another_book = Book.from_string("Дубровский;Пушкин;1841")
    another_book.print_info()
