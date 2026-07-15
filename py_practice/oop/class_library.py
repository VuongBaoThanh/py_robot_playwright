import json
import os
from class_book import Book

class Library:
    def __init__(self, book_file_path: str):
        self.book_file_path = book_file_path
        self.books = self._load_books()
    
    def _load_books(self):
        if not os.path.exists(self.book_file_path):
            raise FileNotFoundError(f"Book file not found!")
        
        with open(self.book_file_path, 'r', encoding='utf8') as file:
            data = json.load(file)
        
        books = []
        for item in data["book"]:
            book = Book(
                name = item["name"],
                author = item["author"],
                year = item["year"],
                status = item["status"]
            )
            books.append(book)
        return books
    
    def list_books_by_keyword(self, keyword: str):
        print(f"List book {keyword}:")
        for book in self.books:
            if hasattr(book, keyword):
                print(getattr(book, keyword))
            else:
                raise ValueError(f"{keyword} is not a valid field.")

    def list_status_books(self):
        for book in self.books:
            if book.is_available():
                print(f"'{book.name}' is available!")
            else:
                print(f"'{book.name}' is unavailable to borrow!")

    def _find_book_by_name(self, book_name: str):
        for book in self.books:
            if book_name == book.name:
                return book
        raise ValueError("Book not found!")

    def borrow_book(self, book_name: str):
        book = self._find_book_by_name(book_name)
        book.borrow()
    
    def return_book(self, book_name: str):
        book = self._find_book_by_name(book_name)
        book.return_book()