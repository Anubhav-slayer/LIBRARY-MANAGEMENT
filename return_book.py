from utlis import books, issued_book
from datetime import datetime
def calculate_fine(extra_days):
    fine = 0
    rate = 10
    week = 1
    while extra_days > 0:
        days = min(extra_days, 7)
        fine += days * rate
        extra_days -= days
        week += 1
        rate = 10 * week
    return fine
def return_book():
    book_name = input("\nEnter book to return: ").strip().upper()
    if book_name in issued_book:
        record = issued_book[book_name]
        issue_date = record["issue_date"]
        allowed_days = record["days"]
        print("\nEnter issue date (DD MM YYYY)")
        d1, m1, y1 = input().split()
        print("Enter return date (DD MM YYYY)")
        d2, m2, y2 = input().split()
        d1 = int(d1); m1 = int(m1); y1 = int(y1)
        d2 = int(d2); m2 = int(m2); y2 = int(y2)
        total_days1 = y1*365 + m1*30 + d1
        total_days2 = y2*365 + m2*30 + d2
        total_days = total_days2 - total_days1
        allowed_days = record["days"]
        print("\nTotal days used:", total_days)
        if total_days > allowed_days:
            extra_days = total_days - allowed_days
            fine = calculate_fine(extra_days)
            print(f"Late by {extra_days} days")
            print(f"Fine = ₹{fine}")
        else:
            print("Returned on time")
        books[book_name] = True
        del issued_book[book_name]
        print(f"Book - {book_name} returned successfully")
    else:
        print("Book was not issued")

