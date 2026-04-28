from utlis import books, issued_book
from datetime import datetime
def issue_book():
    book_name = input("enter the book to issue:").strip().upper()
    if book_name in books:
        student = input("Enter student name: ").strip()
        days = int(input("Enter number of days: "))

        issued_book[book_name] = {
            "student": student,
            "issue_date": datetime.now(),
            "days": days
        }
        books[book_name] = False
        print(f"\nBook - {book_name} issued to {student}")
        print(f"Return within {days} days")
        print("\nFINE STRUCTURE IS :")
        print("For Week 1 ₹10/day")
        print("For Week 2 ₹20/day")
        print("For Week 3 ₹30/day and so on...")

    else:
        print("Book not available")
        books.remove(book_name)
        issued_book.append(book_name)
        print(f"\nbook - {book_name} issued succesfully")
        





        