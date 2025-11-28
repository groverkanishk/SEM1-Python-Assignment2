"""
Name: Kanishk Grover
Date: November 21, 2025
Course: Problem Solving with Python (ETCCCPP103)
Title: Library Book Manager
"""

# Store all books and borrowed records
books = {}
borrowed = {}

def menu():
    """Show main menu"""
    print("\n==========================================")
    print("           LIBRARY BOOK MANAGER")
    print("==========================================")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Exit")
    print("==========================================")

def add_book():
    print("\n--- ADD BOOK ---")
    
    book_id = input("Enter Book ID (e.g., B101): ").upper()
    
    if book_id in books:
        print("Error: This Book ID already exists!")
        return
    
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    copies = int(input("Enter Number of Copies: "))
    
    # Save book details
    books[book_id] = {
        "title": title,
        "author": author,
        "copies": copies
    }
    
    print(f"Book '{title}' added successfully!")

def view_books():
    print("\n--- ALL BOOKS ---")
    
    if len(books) == 0:
        print("No books in library.")
        return
    
    print(f"\n{'Book ID':<10} {'Title':<25} {'Author':<20} {'Copies':<10}")
    print("-" * 65)
    
    for book_id in books:
        info = books[book_id]
        print(f"{book_id:<10} {info['title']:<25} {info['author']:<20} {info['copies']:<10}")

def search_book():
    print("\n--- SEARCH BOOK ---")
    print("1. Search by Book ID")
    print("2. Search by Title")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        # Search by ID
        book_id = input("Enter Book ID: ").upper()
        
        if book_id in books:
            info = books[book_id]
            print("\nBook Found!")
            print(f"Book ID: {book_id}")
            print(f"Title: {info['title']}")
            print(f"Author: {info['author']}")
            print(f"Copies: {info['copies']}")
        else:
            print("Book not found!")
    
    elif choice == "2":
        # Search by title
        search = input("Enter title to search: ").lower()
        found = False
        
        for book_id in books:
            if search in books[book_id]['title'].lower():
                info = books[book_id]
                print(f"\n{book_id} - {info['title']} by {info['author']} ({info['copies']} copies)")
                found = True
        
        if not found:
            print("No books found!")

def borrow_book():
    print("\n--- BORROW BOOK ---")
    
    student_name = input("Enter your name: ")
    book_id = input("Enter Book ID: ").upper()
    
    # Check if student already borrowed a book
    if student_name in borrowed:
        print(f"You already borrowed book {borrowed[student_name]}")
        return
    
    # Check if book exists
    if book_id not in books:
        print("Book ID not found!")
        return
    
    # Check if copies available
    if books[book_id]['copies'] > 0:
        books[book_id]['copies'] = books[book_id]['copies'] - 1
        borrowed[student_name] = book_id
        print(f"Book borrowed successfully!")
        print(f"Remaining copies: {books[book_id]['copies']}")
    else:
        print("Sorry, no copies available!")

def return_book():
    print("\n--- RETURN BOOK ---")
    
    student_name = input("Enter your name: ")
    
    # Check if student borrowed a book
    if student_name not in borrowed:
        print("You have not borrowed any book!")
        return
    
    book_id = borrowed[student_name]
    
    # Increase copies
    books[book_id]['copies'] = books[book_id]['copies'] + 1
    
    # Remove from borrowed list
    del borrowed[student_name]
    
    print(f"Book returned successfully!")
    print(f"Available copies now: {books[book_id]['copies']}")
    
    # Show all borrowed books using list comprehension
    if len(borrowed) > 0:
        print("\nCurrently Borrowed Books:")
        borrowed_list = [f"{student} -> {book}" for student, book in borrowed.items()]
        for item in borrowed_list:
            print(item)

def add_sample_books():
    books["B101"] = {"title": "Python Basics", "author": "Guido", "copies": 5}
    books["B102"] = {"title": "Data Structures", "author": "Cormen", "copies": 3}
    books["B103"] = {"title": "Machine Learning", "author": "Andrew", "copies": 4}
    books["B104"] = {"title": "Web Development", "author": "Adrian", "copies": 2}
    books["B105"] = {"title": "Database Systems", "author": "Raghu", "copies": 6}
    print("5 sample books added!")

# Main program
print("\n*** WELCOME TO LIBRARY BOOK MANAGER ***\n")

# Add sample books
add_sample_books()

# Main loop
while True:
    menu()
    choice = input("\nEnter your choice (1-6): ")
    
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
        print("\nThank you for using Library Book Manager!")
        print("Goodbye!")
        break
    else:
        print("Invalid choice! Please enter 1-6.")
    
    input("\nPress Enter to continue...")