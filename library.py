class Library:
    def __init__(self):
        self.books = []
        
    def add_book(self ,  title , author):
        self.books.append({"title": title , "author": author })
        print(f"The book '{title}' writen by {author} added")
        
    def remove_book(self , title):
        for book in self.books:
            if book["title"].lower == title.lower():
                self.books.remove(book)
                print(f"The book '{title}' removed.")
                return
        print(f"The book '{title}' not found!")
        
    def search_book(self , title):
        results = [book for book in self.books if title.lower() in book["title"].lower() ]
        if results:
            print("fded books:")
            for book in results:
                print(f" - {book['title']} writen by {book['author']}")
                      
        else:
            print("Books not founded")
                
    def show_books(self):
        if not self.books:
            print("The library is empty.")
             
        else:
            print("books list:")
            for idx, book in enumerate(self.books, 1):
                print(f"{idx}. {book['title']} - {book['author']}")