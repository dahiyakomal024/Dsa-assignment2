# ------------------------------
# LIBRARY BOOK MANAGEMENT SYSTEM
# Using Linked List + Stack
# No Classes Used
# ------------------------------

# Each book node = dictionary
# Linked List simulated using a list of dictionaries
# Stack simulated using a Python list

# ------------------------------
# LINKED LIST OPERATIONS
# ------------------------------

def insertBook(book_list, book_id, title, author, status="Available"):
    """Insert a new book at the end of the linked list"""
    book = {
        "BookID": book_id,
        "BookTitle": title,
        "AuthorName": author,
        "Status": status
    }
    book_list.append(book)
    print(f"\n✅ Book '{title}' added successfully!")


def deleteBook(book_list, book_id):
    """Delete a book using BookID"""
    for book in book_list:
        if book["BookID"] == book_id:
            book_list.remove(book)
            print(f"\n🗑 Book '{book['BookTitle']}' deleted successfully!")
            return
    print("\n⚠ Book not found!")


def searchBook(book_list, book_id):
    """Search a book by BookID"""
    for book in book_list:
        if book["BookID"] == book_id:
            print("\n🔍 Book Found:")
            print(f"BookID: {book['BookID']}")
            print(f"Title: {book['BookTitle']}")
            print(f"Author: {book['AuthorName']}")
            print(f"Status: {book['Status']}")
            return
    print("\n⚠ Book not found!")


def displayBooks(book_list):
    """Display all books"""
    if not book_list:
        print("\n📭 No books in the library.")
        return
    print("\n📚 Current Library Books:")
    for book in book_list:
        print(f"[{book['BookID']}] {book['BookTitle']} - {book['AuthorName']} ({book['Status']})")


# ------------------------------
# STACK OPERATIONS FOR UNDO
# ------------------------------

def issueBook(book_list, transaction_stack, book_id):
    """Issue a book (mark as Issued)"""
    for book in book_list:
        if book["BookID"] == book_id:
            if book["Status"] == "Issued":
                print("\n⚠ Book already issued!")
                return
            book["Status"] = "Issued"
            transaction_stack.append(("issue", book_id))
            print(f"\n📘 Book '{book['BookTitle']}' issued successfully!")
            return
    print("\n⚠ Book not found!")


def returnBook(book_list, transaction_stack, book_id):
    """Return a book (mark as Available)"""
    for book in book_list:
        if book["BookID"] == book_id:
            if book["Status"] == "Available":
                print("\n⚠ Book is already available!")
                return
            book["Status"] = "Available"
            transaction_stack.append(("return", book_id))
            print(f"\n📗 Book '{book['BookTitle']}' returned successfully!")
            return
    print("\n⚠ Book not found!")


def undoTransaction(book_list, transaction_stack):
    """Undo the last issue or return operation"""
    if not transaction_stack:
        print("\n⚠ No transactions to undo!")
        return

    action, book_id = transaction_stack.pop()
    for book in book_list:
        if book["BookID"] == book_id:
            if action == "issue":
                book["Status"] = "Available"
                print(f"\n↩ Undo: Book '{book['BookTitle']}' marked as Available again.")
            elif action == "return":
                book["Status"] = "Issued"
                print(f"\n↩ Undo: Book '{book['BookTitle']}' marked as Issued again.")
            return


def viewTransactions(transaction_stack):
    """View recent transactions"""
    if not transaction_stack:
        print("\n📭 No transactions yet.")
        return
    print("\n🧾 Recent Transactions (latest last):")
    for action, book_id in transaction_stack:
        print(f"- {action.title()} Book ID: {book_id}")


# ------------------------------
# MAIN MENU LOOP
# ------------------------------

def main():
    book_list = []
    transaction_stack = []

    while True:
        print("\n========= LIBRARY MENU =========")
        print("1. Insert Book")
        print("2. Delete Book")
        print("3. Search Book")
        print("4. Display All Books")
        print("5. Issue Book")
        print("6. Return Book")
        print("7. Undo Last Transaction")
        print("8. View Transactions")
        print("9. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            insertBook(book_list, book_id, title, author)

        elif choice == "2":
            book_id = int(input("Enter Book ID to delete: "))
            deleteBook(book_list, book_id)

        elif choice == "3":
            book_id = int(input("Enter Book ID to search: "))
            searchBook(book_list, book_id)

        elif choice == "4":
            displayBooks(book_list)

        elif choice == "5":
            book_id = int(input("Enter Book ID to issue: "))
            issueBook(book_list, transaction_stack, book_id)

        elif choice == "6":
            book_id = int(input("Enter Book ID to return: "))
            returnBook(book_list, transaction_stack, book_id)

        elif choice == "7":
            undoTransaction(book_list, transaction_stack)

        elif choice == "8":
            viewTransactions(transaction_stack)

        elif choice == "9":
            print("\n👋 Exiting Library System. Goodbye!")
            break

        else:
            print("\n⚠ Invalid choice! Please try again.")


# Run the program
main()