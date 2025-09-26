from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    year: int


books = [
    Book("Война и мир", "Толстой", 1869),
    Book("Преступление и наказание", "Достоевский", 1866),
    Book("Мастер и Маргарита", "Булгаков", 1967)
]


books_sorted = sorted(books, key=lambda b: b.year)

for book in books_sorted:
    print(book)
