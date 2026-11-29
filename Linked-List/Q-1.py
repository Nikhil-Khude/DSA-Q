class node:
    def __init__(self,value):
        self.data=value
        self.next=None

class sll:
    def __init__(self):
        self.head=None

    def append(self,new_node):
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while(temp.next):
                temp=temp.next
            temp.next=new_node

    def insert(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
        else:
            p=1
            temp=self.head
            while(p != pos-1):
                temp=temp.next
                p+=1
            new_node.next=temp.next
            temp.next=new_node


    def delete(self,value):
        temp=self.head
        prev=None
        if temp.data==value:
            self.head=self.head.next
        else:
            while(temp.data !=value and temp):
                prev=temp
                temp=temp.next
                if temp==None:
                    print("Value is Not Present In list")
            prev.next=temp.next
            temp=None

    def print(self):
        print("List Of Element:-")
        temp=self.head
        while temp.next is not None:
            print(temp.data,end=" ")
            temp=temp.next


obj=sll()
obj.append(node(100))
obj.append(node(200))
obj.append(node(300))
obj.append(node(300))
obj.append(node(400))
obj.append(node(500))
obj.append(node(600))
obj.append(node(700))
obj.append(node(800))
obj.append(node(900))
obj.print()
obj.insert(node(1000),5)
print("\nAfter Insertation:-")
obj.print()

obj.delete(1000)
print("\nAfter Deletation:-")
obj.print()


