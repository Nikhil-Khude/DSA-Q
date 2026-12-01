class node:
    def __init__(self,value):
        self.data=value
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
            temp=self.root
            while True:
                if temp.data>new_node.data:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right


    def inOrder(self,rt):
        if rt is None:
            return
        else:
            self.inOrder(rt.left)
            print(rt.data,end=" ")
            self.inOrder(rt.right)

    def min_max(self,rt):
        temp=rt
        if temp.left is  not None:
            temp=temp.left
        print(temp.data)
        temp=rt
        if temp.right is not None:
            temp=temp.right
        print(temp.data)

    def count(self,rt,value):
        if rt is None:
            return 0
        
        count=0

        if rt.data>value:
            count=1

        count+=self.count(rt.left,value)
        count+=self.count(rt.right,value)

        return count

    def search(self,value):
        temp=self.root
        while(temp is not None): 
            if temp.data==value:
                return True
            elif temp.data>value:
                temp=temp.left
            else: 
                temp=temp.right
        return False
        
    def delt(self,rt,value):
        if rt is None:
            return None
        else:
            if value<rt.data:
                rt.left=self.delt(rt.left,value)
            elif value>rt.data:
                rt.right=self.delt(rt.right,value)
            else:
                if rt.left is None:
                    return rt.right
                if rt.right is None:
                    return rt.left

                succ=self.successor(rt)
                rt.data=succ.data
                rt.right=self.delt(rt.right,succ.data)
        return rt


    def successor(self,temp):
        temp=temp.right
        while(temp is not None and temp.left is not None):
            temp=temp.left
        return temp

    def get_sum(self,rt):
        if rt is None:
            return 0
        else:
            return(rt.data+
                self.get_sum(rt.left)+
                self.get_sum(rt.right))

    def get_count(self,rt):
        if rt is None:
            return 0
        else:
            return(1+
                   self.get_count(rt.left)+
                   self.get_count(rt.right)) 

    def get_avg(self):
        total=self.get_sum(b1.root)
        counts=self.get_count(b1.root)


        if counts==0:
            return 0
        return total/counts   


b1=BST()
b1.insert(node(45))
b1.insert(node(78))
b1.insert(node(32))
b1.insert(node(89))
b1.insert(node(56))
b1.insert(node(92))
b1.insert(node(67))
b1.insert(node(34))
b1.insert(node(85))
b1.insert(node(73))
b1.insert(node(61))
b1.insert(node(98))


print("\nAsending Order Of Score:-")
b1.inOrder(b1.root)


print("Maximum And Minimum value Of Tree:")
b1.min_max(b1.root)

value=int(input("enter the marks:-"))
result=b1.count(b1.root,value)
print("No. of Student Above 50:-",result)


if b1.search(61):
    print("Founded")
else:
    print("Not Founded")

print(b1.get_sum(b1.root))
print(b1.get_count(b1.root))
print(b1.get_avg())