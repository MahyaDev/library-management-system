from .library import Library
from time import sleep
t = 2 # 2 seconds

if __name__ == "__main__":
    lib = Library()
    
    while True:
        print("""
            === Library Menu ===
            1. Add Book
            2. Remove Book
            3. Search Book
            4. Show All Books
            5. Exit
        """)

        while True:
            try:
                choice = int(input("Choose an option: "))
                if choice in range(1, 6):
                    break
                else:
                    print("Invalid choice, try again.")
                    sleep(t)
            except ValueError:
                print("Please enter a number.")
                sleep(t)

        if choice == 1:
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            lib.add_book(title, author)
            print("Book added.")

        elif choice == 2:
            title = input("Enter book title to remove: ")
            if lib.remove_book(title):
                print("Book removed.")
            else:
                print("Book not found.")

        elif choice == 3:
            title = input("Enter book title to search: ")
            result = lib.search_book(title)
            if result:
                print(f"{result['title']} by {result['author']} is available.")
            else:
                print("Book not found.")

        elif choice == 4:
            books = lib.show_books()
            if books:
                for book in books:
                    print(f"{book['title']} by {book['author']}")
            else:
                print("Library is empty.")

        elif choice == 5:
            print("Programme turned off.")
            break