import json
from pathlib import Path
from datetime import date, timedelta


book_id = 1
user_id = 1
logged_in_user_id = None
isLoggedIn = False


# Student Class
class Student:
    def __init__(self, username, age, roll_number, password, email,
                 contact, department, role, user_id):

        self.username = username
        self.age = age
        self.roll_number = roll_number
        self.password = password
        self.email = email
        self.user_id = user_id
        self.role = role
        self.contact = contact
        self.department = department


# Book Class
class Book:
    def __init__(self, title, author, total_copies, price,
                 published_year, domain, book_id,
                 number_of_pages, available_copies):

        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.price = price
        self.published_year = published_year
        self.domain = domain
        self.book_id = book_id
        self.number_of_pages = number_of_pages
        self.available_copies = available_copies


# Borrowed Book Class
class BorrowedBook:
    def __init__(self, book_id, user_id, borrowed_date,
                 return_date, status):

        self.book_id = book_id
        self.user_id = user_id
        self.borrowed_date = borrowed_date
        self.return_date = return_date
        self.status = status


# Create JSON file
def create_file(filename):
    try:
        with open(filename, 'w') as f:
            json.dump([], f)

    except Exception as e:
        print("Error occurred while creating file:", e)


# Initialize files
def initialize_files():
    for filename in ["users.json", "books.json", "borrowed.json"]:
        if not Path(filename).is_file():
            create_file(filename)


# Display Menu
def display_menu():
    print("\nWelcome to the Library Management System .....")
    print("1. Register")
    print("2. Login")
    print("3. Add a book")
    print("4. Display all books")
    print("5. Borrow Book")
    print("9. Exit")


# Store User Data
def store_user_data(user):
    try:
        with open("users.json", 'r') as f:
            data = json.load(f)

        for existing_user in data:
            if existing_user['email'] == user.email:
                print("User already exists")
                return False

        data.append(user.__dict__)

        with open("users.json", 'w') as f_w:
            json.dump(data, f_w, indent=4)

        return True

    except Exception as e:
        print("Error while storing user data:", e)
        return False


# Register
def register():
    try:
        username = input("Enter your username: ")
        age = int(input("Enter your age: "))
        roll_number = input("Enter your roll_number: ")
        password = input("Enter your password: ")
        contact = input("Enter your contact number: ")
        department = input("Enter your department: ")
        email = input("Enter your email: ")

        with open("users.json", "r") as f:
            data = json.load(f)

        user_id = len(data) + 1

        student = Student(
            username, age, roll_number, password,
            email, contact, department, "student", user_id
        )

        if store_user_data(student):
            print("User registered successfully ....")

    except ValueError:
        print("Please enter a valid age.")

    except Exception as e:
        print("Error occurred while registering:", e)


# Validate Credentials
def validate_credentials(email, password):
    global isLoggedIn
    global logged_in_user_id

    try:
        with open("users.json", "r") as f:
            data = json.load(f)

        for user in data:

            if user["email"] == email:

                if user["password"] != password:
                    print("Invalid credentials ....")
                    return

                print("Login successful ...")

                isLoggedIn = True
                logged_in_user_id = user["user_id"]

                return

        print("Please register first and then Login!!!")

    except Exception as e:
        print("Error while validating credentials:", e)


# Login
def login():
    try:
        email = input("Enter your email: ")
        password = input("Enter your password: ")

        validate_credentials(email, password)

    except Exception as e:
        print("Error inside login functionality:", e)


# Store Book
def store_book(book):
    try:
        with open("books.json", "r") as f:
            data = json.load(f)

        data.append(book.__dict__)

        with open("books.json", "w") as f_w:
            json.dump(data, f_w, indent=4)

        return True

    except Exception as e:
        print("Error while storing book:", e)
        return False


# Add Book
def add_book():

    try:
        title = input("Enter the title: ")
        author = input("Enter the author: ")

        total_copies = int(input("Enter total copies: "))
        price = float(input("Enter price of book: "))
        number_of_pages = int(input("Enter number of pages: "))

        available_copies = int(input("Enter available copies: "))

        if total_copies < 0 or available_copies < 0:
            print("Copies cannot be negative.")
            return

        if available_copies > total_copies:
            print("Available copies cannot exceed total copies.")
            return

        published_year = input("Enter published year: ")
        domain = input("Enter domain: ")

        with open("books.json", "r") as f:
            data = json.load(f)

        book_id = len(data) + 1

        book = Book(
            title, author, total_copies, price,
            published_year, domain, book_id,
            number_of_pages, available_copies
        )

        if store_book(book):
            print("Book added successfully ...")

    except ValueError:
        print("Please enter valid numeric values.")

    except Exception as e:
        print("Error while adding book:", e)


# Print Book
def print_book(book):
    print("\n============= Book Info =============")
    print(f"Book ID: {book['book_id']}")
    print(f"Title: {book['title']}")
    print(f"Author: {book['author']}")
    print(f"Total Copies: {book['total_copies']}")
    print(f"Available Copies: {book['available_copies']}")
    print(f"Price: {book['price']}")
    print(f"Domain: {book['domain']}")


# Display Books
def display_books():

    try:
        with open("books.json", "r") as f:
            data = json.load(f)

        if not data:
            print("No books available.")
            return

        for book in data:
            print_book(book)

    except Exception as e:
        print("Error while displaying books:", e)


# Store Borrowed Book
def store_borrowed_book(book_id):

    today = date.today()
    return_date = today + timedelta(days=14)

    borrowed_book = BorrowedBook(
        book_id,
        logged_in_user_id,
        today.isoformat(),
        return_date.isoformat(),
        "borrowed"
    )

    with open("borrowed.json", "r") as f:
        data = json.load(f)

    data.append(borrowed_book.__dict__)

    with open("borrowed.json", "w") as f_w:
        json.dump(data, f_w, indent=4)


# Borrow Book
def borrow_book():

    try:

        if not isLoggedIn:
            print("Please login first to borrow books.")
            return

        display_books()

        book_id = int(input("\nEnter the book ID: "))

        with open("borrowed.json", "r") as b_f:
            borrowed_data = json.load(b_f)

        borrowed_books = 0

        for book in borrowed_data:
            if (book["user_id"] == logged_in_user_id
                    and book["status"] == "borrowed"):
                borrowed_books += 1

        if borrowed_books >= 3:
            print("Maximum borrowing limit is 3 books.")
            return

        with open("books.json", "r") as f:
            book_data = json.load(f)

        book_found = False

        for book in book_data:

            if book_id == book["book_id"]:

                book_found = True

                if book["available_copies"] > 0:

                    book["available_copies"] -= 1

                    with open("books.json", "w") as f_w:
                        json.dump(book_data, f_w, indent=4)

                    store_borrowed_book(book_id)

                    print("Book borrowed successfully ...")
                    print("Return date:",
                          (date.today() + timedelta(days=14)).isoformat())

                else:
                    print("The book is not available.")

                return

        if not book_found:
            print("Invalid book ID.")

    except ValueError:
        print("Please enter a valid book ID.")

    except Exception as e:
        print("Exception while borrowing book:", e)


# Select Option
def select_option():

    try:
        option = int(input("\nPlease select an option above: "))

        if option == 1:
            register()

        elif option == 2:
            login()

        elif option == 3:
            add_book()

        elif option == 4:
            display_books()

        elif option == 5:
            borrow_book()

        elif option == 9:
            print("Exiting the program ....")
            exit()

        else:
            print("Invalid option.")

    except ValueError:
        print("Please enter a valid menu option.")


# Main Function
def main():

    initialize_files()

    while True:
        display_menu()
        select_option()


main()
