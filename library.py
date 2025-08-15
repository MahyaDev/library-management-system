class Library():
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        book = {"title": title, "author": author}
        self.books.append(book)
        return True
    
    def remove_book(self, title):
        for book in self.books:
            if book["title"] == title:
                self.books.remove(book)
                return True
        return False
    
    def search_book(self, title):
        for book in self.books:
            if book["title"] == title:
                return book
        return None

    def show_books(self):
        if not self.books:
            return []
        else:
            return self.books