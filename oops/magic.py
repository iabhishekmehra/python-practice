#magic methods are the methods that start and end with double underscore. magic methods allow us to define and modify
#objects behaviour

class Book:
    def __init__(self,title:str, author:str, num_pages:int):
        self.title = title
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f"{self.title} by {self.author}"
    
    def __lt__(self,book):
        return self.num_pages < book.num_pages
    
    def __gt__(self,book):
        return self.num_pages > book.num_pages

    def __eq__(self,book):
        return self.author == book.author and self.title == book.title
    
    def __getitem__(self,item:str):
        if item == "author":
            return self.author
        elif item == "title":
            return self.title
        else:
            return f"Key {item} doesn't exist"
    
    def __contains__(self,keyword):
        return keyword in self.title or keyword in self.author
    
book1 = Book("Harry Potter","J. K. Rowling", 250)
book2 = Book("Discovery of India", "Jawaharlal Nehru", 230)
book3 = Book("Harry Potter","J. K. Rowling", 250)

print(book1['author'])
print("Rowling" in book1)
print(book1 > book2)
print(book1 == book3)