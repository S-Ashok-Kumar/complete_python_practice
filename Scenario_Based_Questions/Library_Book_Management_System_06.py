"""
🎯 Project: Library Book Management System
🌍 Real-world Scenario
A library wants a simple system to manage its books. The librarian should be able to:
Add a book
View all books
Search for a book
Borrow a book
Return a book
This is a simplified version of how many library systems work.

Requirements
Step 1: Create a Book class
Instance Variables
book_id
title
author
is_available
When a book is created, is_available should be True by default.

Methods
1. display_book()
Example:
Book ID      : 101
Title        : Python Basics
Author       : Ashok
Status       : Available

2. borrow_book()
Rules:
If the book is available:
Book Borrowed Successfully
Change:
is_available = False
Otherwise:
Book is already borrowed

3. return_book()
Rules:
If already borrowed:
Book Returned Successfully
Otherwise:
Book is already available

Step 2
Create at least 3 Book objects.
Example:
Book 1
Book 2
Book 3
Store them in a list.

Step 3
Create a menu.
===== Library Menu =====
1. View All Books
2. Search Book by ID
3. Borrow Book
4. Return Book
5. Exit
The menu should repeat until the user chooses Exit.

Searching
If Book ID exists
Display its details.
Otherwise,
Book Not Found

Borrow
Ask for Book ID.
If found
Call:
borrow_book()

Return
Ask for Book ID.
If found
Call:
return_book()
------------------------------------------
Example Flow
===== Library Menu =====
1. View All Books
2. Search Book
3. Borrow Book
4. Return Book
5. Exit

Choose: 3

Enter Book ID:
102

Book Borrowed Successfully
"""

class Book:

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = True

    def display_book(self):
        print(f"Book ID   : {self.book_id}")
        print(f"Title     : {self.title}")
        print(f"Author    : {self.author}")
        print(f"Status    : {'Available' if self.is_available else 'Borrowed'}")
        print("-" * 30)

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            print("Book Borrowed Successfully")
        else:
            print("Book is already borrowed by another user")

    def return_book(self):
        if not self.is_available:
            self.is_available = True
            print("Book Returned Successfully")
        else:
            print("Book is already available in the library. OR available for borrowing")


# ------------------------------
# Create Books
# ------------------------------

books = [
    Book(101, "Python Basics", "Ashok"),
    Book(102, "Java Programming", "Rahul"),
    Book(103, "SQL Mastery", "Kiran")
]


# ------------------------------
# Helper Function: Search by Book ID
# ------------------------------

def search_book_by_id(book_id):
    for book in books:
        if book.book_id == book_id:
            return book
    return None

# # ------------------------------
# # Helper Function: Search by title
# # ------------------------------
# def search_book_by_title(title):
#     for book in books:
#         if book.title == title:
#             return book
#     return None

# ------------------------------
# Menu
# ------------------------------

while True:

    print("\n===== Library Menu =====")
    print("1. View All Books")
    print("2. Search Book by ID")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    option = int(input("Enter your choice: "))

    match option:

        case 1:
            print("\n--- Book List ---")
            for book in books:
                book.display_book()

        case 2:
            book_id = int(input("Enter Book ID: "))
            book = search_book_by_id(book_id)

            if book:
                book.display_book()
            else:
                print("Book Not Found")

        case 3:
            book_id = int(input("Enter Book ID to Borrow: "))
            book = search_book_by_id(book_id)

            if book:
                book.borrow_book()
            else:
                print("Book Not Found")

        case 4:
            book_id = int(input("Enter Book ID to Return: "))
            book = search_book_by_id(book_id)

            if book:
                book.return_book()
            else:
                print("Book Not Found")

        case 5:
            print("Thank You for Using Library Services")
            break

        case _:
            print("Invalid Choice")