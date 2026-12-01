class node:
    def __init__(self,Book_ID, Book_Name, Author_Name, Price):
        self.Book_ID=Book_ID
        self.Book_Name=Book_Name
        self.Author_Name=Author_Name
        self.Price=Price
        self.next=None

class sll:
    def __init__(self):
        self.head=None

    def add(self,Book_ID, Book_Name, Author_Name, Price):
        new_node=node(Book_ID, Book_Name, Author_Name,Price)

        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node

    def search(self,Book_ID):
        temp=self.head
        while temp is not None:
            if temp.Book_ID == Book_ID:
                return temp

            temp=temp.next

        return None

    def update(self,Book_ID,Price):
        temp=self.search(Book_ID)

        if temp is not None:
            temp.Price=Price
            print("Updated Price",temp.Price)
        else:
            print("Object not Found")


    def delt(self,Book_ID):
        prev=None
        temp=self.head
        while temp is not None:
            if temp.Book_ID==Book_ID:
                if prev is None:
                    self.head=temp.next
                else:
                    prev.next=temp.next
                print("Product Deleted")
                return
            prev=temp
            temp=temp.next

    def display(self):
        temp=self.head
        while temp is not None:
            print("Id",temp.Book_ID)
            print("Nmae:-",temp.Book_Name)
            print("Author:-",temp.Author_Name)
            print("Price:-",temp.Price)
            print("____________________")
            
            temp=temp.next

    def highest(self):
        if self.head is None:
            print("List Is Empty")
            return
        temp=self.head
        high=temp
        while temp is not None:
            if temp.Price>high.Price:
                high=temp

            temp=temp.next

        print("Highest Price Product:-",high.Book_Name)
        print("Price:-",high.Price)

    def below(self,Price):
        temp=self.head
        while temp is not None:
            if temp.Price<Price:
                print("Id",temp.Book_ID)
                print("Nmae:-",temp.Book_Name)
                print("Author:-",temp.Author_Name)
                print("Price:-",temp.Price)
                print("____________________")
            
            temp=temp.next


s=sll()
s.add(101, "Python", "James", 550)
s.add(102, "Java", "Herbert", 750)
s.add(103, "C++", "Bjarne", 650)


s.display()

result=s.search(102)
if result is not None:
    print("Book ID:", result.Book_ID)
    print("Book Name:", result.Book_Name)
    print("Author:", result.Author_Name)
    print("Price:", result.Price)
else:
    print("Book Not Found")

s.update(102,1000)

s.delt(102)

s.highest()

s.below(600)