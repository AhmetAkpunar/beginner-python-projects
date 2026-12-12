
# ✅ Project 6: Mini Library Management System
# Practice dictionaries, sets, loops, and string methods.

# Library dictionary:

# Menu options:

# 1 - Add Book
# 2 - Borrow Book
# 3 - Return Book
# 4 - View All Books
# 5 - Exit
# Features:

# Add new book (Available)
# Borrow → Borrowed
# Return → Available
# Show all books + statistics
# Exit
# 👉 Extra:

# Make book names case-insensitive (lower()).
# Track borrowed books in a set.
# Prevent adding duplicate books.

# add_book = int(input("Eklenecek kitap sayısı giriniz: "))

# for i in range(add_book):
#     name_of_book = input("Name of the book: ")
#     library[name_of_book] = "available"



#Library
library = {
    "Python101": "Available",
    "DataScience": "Available",
    "Algorithms": "Available"
}

#Lower Case

lower_case_books ={}

for book_names, status in library.items():
    lower_case_books[book_names.lower()] =status
    
user_choice=0
your_borrowed_books =set()

while user_choice!=5:
   
    #Menu options
    print("Menu Options:\n1- Add Book\n2- Borrow Book\n3- Return Book\n4- View All Books\n5- Exit")
    user_choice = int(input("Please enter a number above: "))
    
    if user_choice==1 :  #1- Add Book
        
        print("1- Add Book :")
        add_book = int(input("Choose the number of books to add: "))
        
        for i in range(add_book):
            name_of_book = input("Name of the book: ").lower()
        
            if name_of_book in lower_case_books:
                print("This book already exists!")
            else: 
                lower_case_books[name_of_book]="Available" 
                print(f"{name_of_book} succesfully added!")    
            
    elif user_choice==2: #2- Borrow Book
        
        print(f"2- Borrow Book\n{lower_case_books}")
        book_borrow = input("Please enter the name of book you want to borrow: ").lower()
        
        if book_borrow not in lower_case_books:
            print("That book does not exist!")
            
        elif lower_case_books[book_borrow] == "Borrowed":
            print("That book was already borrowed!")
        
        else: 
            lower_case_books[book_borrow] ="Borrowed"
            your_borrowed_books.add(book_borrow)
            print(f"You have successfully borrowed {book_borrow}\nYour borrowed books:{your_borrowed_books}")
            
    elif user_choice==3: #3- Return Book
        print(f"3- Return Book\n{lower_case_books}")
        return_book = input("Please enter name of the book you want to return: ").lower()
        
        if return_book not in lower_case_books:
            print("That book does not exist!")
            
        elif return_book not in your_borrowed_books:
             print("You cannot return a book you haven't borrowed!")
        
        else:
            lower_case_books[return_book] = "Available"
            your_borrowed_books.remove(return_book)
            print(f"You have successfully returned the book {return_book}\nYour borrowed list: {your_borrowed_books}")        
            
    elif user_choice==4: #4- View All Books
        
        print(f"4- View All Books\n{lower_case_books}")
        available_books=0
        borrowed_books=0
        lower_case_books_count = len(lower_case_books)
        
        for status in lower_case_books.values():
            if status == "Available":
                available_books+=1
            else:
                borrowed_books+=1
        print(f"Total numbers of books in the library: {lower_case_books_count}\nAvailable books: {available_books}\nBorrowed books: {borrowed_books}")

    elif user_choice==5: #5- Exit
        print("Have a nice day!")
        
    else:
        print("Please enter a valid number between 1-5!")
