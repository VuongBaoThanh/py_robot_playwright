

class Book:
    def __init__(self, name: str, author: str, year: str, status: str):
        self.name = name 
        self.author = author
        self.year = year
        self.status = status
    
    def is_available(self) -> bool:
        return self.status == "available"
    
    def borrow(self):
        if not self.is_available():
            raise ValueError(f"{self.name} is already borrowed.")
        self.status = "borrowed"
    
    def return_book(self):
        if self.is_available():
            raise ValueError(f"{self.name} is already available.")
        self.status = "available"
    
    def __str__(self):
        return f"{self.name} - {self.author} ({self.year}) [{self.status}]"