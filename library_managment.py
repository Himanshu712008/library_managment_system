# Library managment system

class Library:
        def __init__(self):
            self.books = []
            self.issued_books = []

            try:
                with open("books.txt") as file:
                    for line in file.readlines():
                        book = line.strip()
                        self.books.append(book)

                with open("issued_books.txt") as file:
                    for line in file.readlines():
                        book = line.strip()
                        self.issued_books.append(book)

            except FileNotFoundError:
                pass

        def add_book(self):
            book: str = input("Enter book to add : ").strip()
        
            self.books.append(book)

            with open("books.txt", 'a') as file:
                file.write(f"\n{book}")

            print(f"Book: {book} added succesfully.")
            print()

        def issue_book(self):
            book_to_issue: str = input("Enter book to issue : ").strip()

            if book_to_issue not in self.books:
                print(f"Book: {book_to_issue} is not available currently")
                print()
            
            else:
                self.books.remove(book_to_issue)
                self.issued_books.append(book_to_issue)

                with open("books.txt", 'r') as file:
                    lines = file.readlines()

                with open("books.txt", 'w') as file:
                    for line in lines:
                        if line.strip() != book_to_issue.strip():
                            file.write(line)

                with open("issued_books.txt", 'a') as file:
                    file.write(f"{book_to_issue}\n")

                print(f"Book: {book_to_issue} issued succesfully!!!")
                print()

        def return_book(self):

            book_to_return: str = input("Enter Book to return : ").strip()

            if book_to_return not in self.issued_books:
                print(f"Book: {book_to_return} is not issued currently")
                print()
            
            else:
                self.issued_books.remove(book_to_return)
                self.books.append(book_to_return)

                with open("issued_books.txt", 'r') as file:
                    lines = file.readlines()

                with open("issued_books.txt", 'w') as file:
                    for line in lines:
                        if line.strip() != book_to_return.strip():
                            file.write(line)

                with open("books.txt", 'a') as file:
                    file.write(f"\n{book_to_return}")
                print(f"Book: {book_to_return} returned succesfully!!!")
                print()

        def available_books(self):
            print(f"Available books are : ")
            for book in self.books:
                print(f"-{book}")
            print()