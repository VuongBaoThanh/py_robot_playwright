from class_library import Library


def main():
    lib = Library("././test_data/book.json")

    # for book in lib._load_books(): 
    #     print(book)
    print("------------------------------------\n")
    lib.list_status_books()
    print("------------------------------------\n")
    lib.borrow_book("Số Đỏ")
    print("------------------------------------\n")
    lib.list_status_books()

    lib.return_book("Số Đỏ")
    print("------------------------------------\n")
    lib.list_status_books()

if __name__ == "__main__":
    main()
