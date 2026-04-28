from utlis import books
def add_book():
    name = input("\nEnter book name: ").strip().upper()
    if name in books:
        print("Book already exists.")
    else:
        books[name] = True
        print(f"Book '{name}' added successfully.")
    