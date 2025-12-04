books = {
    'Book1': 5,
    'Book2': 6,
    'Book3': 10
}

book_name = input("Enter the name of the book: ")

while True:
    copies = input("Enter number of copies you want to buy: ")
    if copies.isdigit():
        copies = int(copies)
        break
    else:
        print("Please enter a valid number.")

if book_name in books:
    if books[book_name] >= copies:
        print("Available")
    elif books[book_name] < copies:
        print("Partially Available")
else:
    print("Unavailable")
