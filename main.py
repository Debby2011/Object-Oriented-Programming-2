class Library:
    def __init__(self,list,name):
        self.booklist=list
        self.name=name
        self.lendDict={}
    def displayBooks(self):
        print(f"We have these books in our library: {self.name}")   
        for book in self.booklist:
            print(book)
    def lendBook(self,user,book):
        if book not in self.lendDict.keys():
            self.lendDict.update({book:user})
            print("Lender-book database has been updated, you can take the book")
        else:
            print(f"Book is being used by {self.lendDict[book]}")             
    def addBook(self,book):
        self.booklist.append(book)
        print(f"The book {book} has been added to the list")
    def returnBook(self,book):
        self.lendDict.pop(book) 

if __name__=="__main__":
    books=Library(["Python","Harry Porter","The Thing Around Your Neck", "Dork Diaries", "Half of A Yellow Sun", "Things Fall Apart"], "Smart Readers")

    while (True):
        print(f"WELCOME TO THE {books.name} LIBRARY. ENTER CHOICE TO CONTINUE: ")
        print(f"1. Display Books\n2. Lend Book\n3.Add Book\n4.Return Book")
        choice=input()
        if choice not in ["1","2","3","4"]:
            print("Please enter a valid option")
            continue 
        else:
            choice=int(choice)

        if choice==1:
            books.displayBooks()
        elif choice==2:
            book=input("Name of book: ")
            user=input("Enter your name: ")
            books.lendBook(user,book)
        elif choice==3:
            book=input("Name of book: ")
            books.addBook(book)
        elif choice==4:
            book=input("Name of book: ")
            books.returnBook(book)            
        else:
            print("Not a valid option")

        print("Press q to quit and c to continue")
        choice2=""
        while(choice2!="c" and choice2!="q"):
            choice2=input()
            if choice2=="q":
                exit()
            elif choice2=="c":
                continue    