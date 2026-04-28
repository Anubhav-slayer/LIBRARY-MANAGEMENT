from utlis import books
def show_books():
    if len(books)==0: print("books not valid")
    else :
        print("\n availabe books")
        for i in books:
            print(i)
