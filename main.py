from library import Library

def main():
    lib = Library()

    while True:
        print("\n--- Library Management System ---")
        print("1. add Book")
        print("2. Remove Book")
        print("3. Search Books")
        print("4. Show all Books")
        print("5. Exit")

        choice = input(" Select: ")

        if choice == "1":
            title = input(" book title: ")
            author = input(" Author name : ")
            lib.add_book(title, author)
        elif choice == "2":
            title = input("  book title for remove : ")
            lib.remove_book(title)
        elif choice == "3":
            title = input("  Search : ")
            lib.search_book(title)
        elif choice == "4":
            lib.show_books()
        elif choice == "5":
            print(" Exit")
            break
        else:
            print("❌   Undefine.")

if __name__ == "__main__":
    main()

