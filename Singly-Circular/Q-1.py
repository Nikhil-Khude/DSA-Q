class node:
    def __init__(self,value):
        self.data=value
        self.next=None

class csl:
    def __init__(self):
        self.head=None
    def append(self,new_node):
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while(temp.next != self.head):
                temp=temp.next
            temp.next=new_node
        new_node.next=self.head

    def insert(self,new_node,pos):
        if pos==1:
            temp=self.head
            while(temp.next != self.head):
                temp=temp.next
            new_node.next=self.head
            self.head=new_node
            temp.next=self.head
        else:
            p=1
            temp=self.head
            while(p!=pos-1 and temp.next !=self.head):
                p+=1
                temp=temp.next
            new_node.next=temp.next
            temp.next=new_node

    
    def delete(self,value):
        temp=self.head
        prev=None
        if temp.data==value:
            while(temp.next != self.head):
                temp=temp.next
            self.head=self.head.next
            temp.next=self.head
        else:
            while(temp.data != value):
                prev=temp
                temp=temp.next
                if temp ==self.head:
                    print("Value is not present in the list")
                    return
            prev.next=temp.next
            temp=None
    def print(self):
        print("List Of Element:")
        temp=self.head
        while(True):
            print(temp.data,end=" ")
            temp=temp.next
            if temp==self.head:
                break

obj=csl()
obj.append(node(10))
obj.append(node(20))
obj.append(node(30))
obj.append(node(40))
obj.append(node(50))
obj.append(node(60))
obj.append(node(70))
obj.print()

obj.insert(node(90),2)
print("\nAfter Insertation")
obj.print()


obj.delete(100)
print("\nAfter Deletation")
obj.print()

        