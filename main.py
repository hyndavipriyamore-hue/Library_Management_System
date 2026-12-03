# Library Management System

books = [
    {"id": 1, "name": "Python Basics", "author": "priya",
     "issued": False},

    {"id": 2, "name": "Java Programming", "author": "lohith",
     "issued": False},

    {"id": 3, "name": "Data Structures", "author": "rani",
     "issued": False}
]


# 1. Display Books
def display_books():
    print("\n----- Available Books -----")

    for book in books:
        status = "Issued" if book["issued"] else "Available"

        print(
            f"ID: {book['id']} | "
            f"Name: {book['name']} | "
            f"Author: {book['author']} | "
            f"Status: {status}"
        )


# 2. Search Books
def search_book():
    name = input("Enter book name: ").strip()

    for book in books:
        if book["name"].lower() == name.lower():
            print("\nBook Found!")
            print(book)
            return

    print("Book not found!")


# 3. Add Books
def add_book():
    name = input("Enter book name: ").strip()
    author = input("Enter author name: ").strip()

    if not name or not author:
        print("Book name and author cannot be empty!")
        return

    new_id = max((book["id"] for book in books), default=0) + 1

    books.append({
        "id": new_id,
        "name": name,
        "author": author,
        "issued": False
    })

    print("Book added successfully!")


# 4. Issue Books
def issue_book():
    try:
        book_id = int(input("Enter book ID to issue: "))
    except ValueError:
        print("Please enter a valid ID!")
        return

    for book in books:
        if book["id"] == book_id:

            if book["issued"]:
                print("Book is already issued!")
            else:
                book["issued"] = True
                print("Book issued successfully!")

            return

    print("Book ID not found!")


# 5. Return Books
def return_book():
    try:
        book_id = int(input("Enter book ID to return: "))
    except ValueError:
        print("Please enter a valid ID!")
        return

    for book in books:
        if book["id"] == book_id:

            if book["issued"]:
                book["issued"] = False
                print("Book returned successfully!")
            else:
                print("This book was not issued!")

            return

    print("Book ID not found!")


# 6. Delete Books
def delete_book():
    try:
        book_id = int(input("Enter book ID to delete: "))
    except ValueError:
        print("Please enter a valid ID!")
        return

    for book in books:
        if book["id"] == book_id:

            if book["issued"]:
                print("Return the book before deleting it!")
                return

            books.remove(book)
            print("Book deleted successfully!")
            return

    print("Book ID not found!")


# 7. Main Menu
while True:

    print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
    print("1. Display Books")
    print("2. Search Books")
    print("3. Add Books")
    print("4. Issue Books")
    print("5. Return Books")
    print("6. Delete Books")
    print("7. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        display_books()

    elif choice == "2":
        search_book()

    elif choice == "3":
        add_book()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        delete_book()

    elif choice == "7":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice! Please try again.")