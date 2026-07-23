# main file 
import time
from library_managment import Library

def main():
    library = Library()

    while True:
        print("1 - To add a Book")
        print("2 - To issue a Book")
        print("3 - To return a Book")  
        print("4 - To see available books")
        print("5 - To exit")
        choise = input("Enter Your choise : ")

        if choise == "1":
            library.add_book()
        elif choise == "2":
            library.issue_book()
        elif choise == "3":
            library.return_book()
        elif choise == "4":
            library.available_books()
        elif choise == "5":
            print("Closing website...")
            time.sleep(2)
            print("Have a nice day.")
            break
        else:
            print("Invalid choise")

if __name__ == "__main__":
    main()
