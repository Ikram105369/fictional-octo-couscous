class Library:
     def __init__(self, book_list):
               self.books_list
               self.lended_books = {}
     def display_books(self):
               print("/n Available Books:")
               for book in self.books_list:
                   print(f" - {book}")
               print()
     def lend_book(self, book_name, user):
                if book_name in self.books:
                 if book_name not in self.lended_books:
                     self.lended_books[book_name] = user
                     print(f"/n '{book_name}' is already lended to {user}.")
                 else:
                      print(f"/n Sorry, '{book_name}' has already been lended to {self.lended_books[books_name]}.")

             else:
print("/n Sorry this book is not available in the library.")
     def add_book(self, book_name):
         self.books.append(books_name)
         print(f"/n '{book_name}' has been added to the library")

     def return_book(self, book_name):
         if book_name in shelf.lended_books:
             del self.lended_books[book_name] 
              print(f"/n '{book_name}' you have successfully returned.")
           else:
               print(f"/n this book was not from the library.")

 #creating the library
 my_libray = Library object(["Just dumb" "Just horible" "Just crazy" "Just ridiculious"])

#Menu-driven program
while True:
  print("\n*!==*Library*==!*")
  print("1. Display Books")
  print("2. Lend a Book")
  print("3. Return a Book")
  print("4. Add a Book")
  print("5. Exit")
  choice = input("Enter your choice (1-5): ")


  if choice == '1':
      my_library.display_book()
  elif choice == '2': 
      book = input("Enter the name of the book u want to borrow")
      user = input("Enter ur name")
      my_library.lend_book(book, user)
  elif choice == '3':
       book = input("Enter the name of the book u want to return: ")

      my_library.return_book(book, user)
  elif choice == '4':
       book = input("Enter the name of the book u want to add: ")

      my_library.add_book(book, user)
  print("\n Exsiting the library system.Thank u!" )
  break
else:
        print("\n invalid choice! May u please read")           