import json
import os
from datetime import datetime

# ============================================================
#   Library Management System for Rockview University
# by Ayanda Nhlongwane
# ============================================================

DATAFILE = "library_data.json"

# ------------------------------------------------------------
# Utility function to load saved data from JSON file
# ------------------------------------------------------------
def load_data():
    if not os.path.exists(DATAFILE):
        return []  # return empty list if no file exists
    with open(DATAFILE, "r") as f:
        return json.load(f)

# ------------------------------------------------------------
# this function is for save data permanently
# ------------------------------------------------------------
def save_data(data):
    with open(DATAFILE, "w") as f:
        json.dump(data, f, indent=4)

# ------------------------------------------------------------
# Book Class object oriented program
# ------------------------------------------------------------
class Book:
    def __init__(self, book_id, title, author, year, status="Available",
                 borrower=None, date_borrowed=None):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.status = status
        self.borrower = borrower
        self.date_borrowed = date_borrowed

    def to_dict(self):
        """Convert book object to dictionary for JSON saving"""
        return {
            "Book ID": self.book_id,
            "Title": self.title,
            "Author": self.author,
            "Year": self.year,
            "Status": self.status,
            "Borrower": self.borrower,
            "Date Borrowed": self.date_borrowed
        }

# ------------------------------------------------------------
# code for adding a book
# ------------------------------------------------------------
def add_book():
    try:
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        year = int(input("Enter Year Published: "))

        data = load_data()

        # Prevent duplicate IDs
        for b in data:
            if b["Book ID"] == book_id:
                print("\n A book with that ID already exists!")
                return

        new_book = Book(book_id, title, author, year)
        data.append(new_book.to_dict())
        save_data(data)
        print("\n Book added successfully!")

    except ValueError:
        print("\n Year must be a number!")


# ------------------------------------------------------------
# code for viewing all books
# ------------------------------------------------------------
def view_books():
    data = load_data()

    if not data:
        print("\n No books available.")
        return

    print("\n================ ALL BOOKS ================")
    for b in data:
        print(f"""
Book ID       : {b['Book ID']}
Title         : {b['Title']}
Author        : {b['Author']}
Year          : {b['Year']}
Status        : {b['Status']}
Borrower      : {b['Borrower']}
Date Borrowed : {b['Date Borrowed']}
-------------------------------------------""")
# ------------------------------------------------------------
# search book id or title
# ------------------------------------------------------------
def search_book():
    search = input("Enter Book ID or Title to search: ").lower()
    data = load_data()

    for b in data:
        if b["Book ID"].lower() == search or b["Title"].lower() == search:
            print("\n===== BOOK FOUND =====")
            print(f"""
Book ID       : {b['Book ID']}
Title         : {b['Title']}
Author        : {b['Author']}
Year          : {b['Year']}
Status        : {b['Status']}
Borrower      : {b['Borrower']}
Date Borrowed : {b['Date Borrowed']}
""")
            return

    print("\n Book not found.")


# ------------------------------------------------------------
# Borrow book
# ------------------------------------------------------------
def borrow_book():
    book_id = input("Enter Book ID to borrow: ").lower()
    data = load_data()

    for b in data:
        if b["Book ID"].lower() == book_id:
            if b["Status"] == "Borrowed":
                print("\n This book is already borrowed!")
                return

            borrower = input("Enter borrower's name: ")
            date_borrowed = str(datetime.now().date())

            b["Status"] = "Borrowed"
            b["Borrower"] = borrower
            b["Date Borrowed"] = date_borrowed

            save_data(data)
            print("\n Book borrowed successfully!")
            return

    print("\n Book not found.")
# ------------------------------------------------------------
# Return book
# ------------------------------------------------------------
def return_book():
    book_id = input("Enter Book ID to return: ").lower()
    data = load_data()

    for b in data:
        if b["Book ID"].lower() == book_id:
            if b["Status"] == "Available":
                print("\n This book is not currently borrowed.")
                return

            b["Status"] = "Available"
            b["Borrower"] = None
            b["Date Borrowed"] = None

            save_data(data)
            print("\n Book returned successfully!")
            return

    print("\n Book not found.")
# ------------------------------------------------------------
# Delete book
# ------------------------------------------------------------
def delete_book():
    target = input("Enter Book ID or Title to delete: ").lower()
    data = load_data()

    new_data = [b for b in data if not (
        b["Book ID"].lower() == target or b["Title"].lower() == target
    )]

    if len(new_data) == len(data):
        print("\n Book not found.")
        return

    save_data(new_data)
    print("\n Book deleted successfully!")
# ------------------------------------------------------------
# MENU SYSTEM 
# ------------------------------------------------------------
def menu():
    while True:
        print("""
==== THE ROCKVIEW LIBRARY MANAGEMENT SYSTEM ====
1. Add Book
2. View All Books
3. Search Book
4. Borrow Book
5. Return Book
6. Delete Book
7. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            borrow_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            delete_book()
        elif choice == "7":
            print("\nGoodbye!")
            break
        else:
            print("\n Invalid choice. Please try again.")
# ------------------------------------------------------------
# this is my program for library management system 2024066316 ayanda nhlongwane
# ------------------------------------------------------------
if __name__ == "__main__":
    menu()
