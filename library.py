class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title, author):
        self.books.append({"title": title, "author": author, "available": True})
        return f"{title} added successfully"

    def remove_book(self, title):
        for book in self.books:
            if book["title"].lower() == title.lower():
                self.books.remove(book)
                return f"{title} removed"
        return "Book not found"

    def search_book(self, title):
        for book in self.books:
            if title.lower() in book["title"].lower():
                return book
        return "Book not found"

    def issue_book(self, title):
        for book in self.books:
            if book["title"].lower() == title.lower() and book["available"]:
                book["available"] = False
                return f"{title} issued"
        return "Book not available"

    def return_book(self, title):
        for book in self.books:
            if book["title"].lower() == title.lower():
                book["available"] = True
                return f"{title} returned"
        return "Book not found"

    def list_books(self):
        return self.books
