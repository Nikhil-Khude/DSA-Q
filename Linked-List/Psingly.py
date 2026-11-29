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
            while(temp.next != None):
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
            while(temp.data != value and temp):
                prev=temp
                temp=temp.next
                if temp==None:
                    print("Value is Not Present in the list")
                    return
            prev.next=temp.next
            temp=None

    def print(self):
        print("Element of List:-")
        temp=self.head
        while(temp):
            print(temp.data,end=" ")
            temp=temp.next
        


obj=sll()
obj.append(node(10))
obj.append(node(20))
obj.append(node(30))
obj.append(node(40))
obj.append(node(50))
obj.append(node(60))
obj.append(node(70))
obj.append(node(80))
obj.print()
obj.insert(node(90),1)
print("\nAfter Insertation")
obj.print()
obj.delete(90)
print("\nAfter Deletation")
obj.print()

