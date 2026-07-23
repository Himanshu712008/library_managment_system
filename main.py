# main file 
import time
from library_managment import Library

def main():
    library = Library()

    while True:
        print("======== Library managment System ========")
        print("1 - To add a Book")
        print("2 - To issue a Book")
        print("3 - To return a Book")  
        print("4 - To see available books")
        print("5 - To exit")
        print()
        choise = input("Enter Your choise : ")
        print("==========================================")

        if choise == "1":
            library.add_book()
            time.sleep(1)
        elif choise == "2":
            library.issue_book()
            time.sleep(1)
        elif choise == "3":
            library.return_book()
            time.sleep(1)
        elif choise == "4":
            library.available_books()
            time.sleep(1)
        elif choise == "5":
            print("Closing website...")
            time.sleep(1)
            print("Have a nice day.")
            break
        else:
            print("Invalid choise")

if __name__ == "__main__":
    main()
