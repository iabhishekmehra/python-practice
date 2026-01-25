# aggregation 
class Library:
    books = []
    def __init__(self,lib_name:str):
        self.lib_name = lib_name

    def add_book(self,book:Book):
        self.books.append(book)

    def list_book(self):
        return [f'{book.title} by {book.author}' for book in self.books]
    
class Book:
    def __init__(self,title:str,author:str):
        self.title = title 
        self.author = author
    
library = Library("Indore Library")
book1 = Book("Harry Potter","J. K. Rowling")
book2 = Book("Discovery of India","Jawaharlal Nehru")

library.add_book(book1)
library.add_book(book2)
for book in library.list_book():
    print(book)