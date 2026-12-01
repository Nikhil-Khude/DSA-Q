class node:
    def __init__(self,value):
        self.left=None
        self.right=None
        self.data=value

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

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def min_max(self,rt):
        temp=rt
        while temp.left is not None:
            temp=temp.left
        print("\nMin No:-",temp.data)

        temp=rt
        while temp.right is not None:
            temp=temp.right
        print("\nMax NoL-",temp.data)

    def above60(self,rt,value):
        if rt is None:
            return 0
        count=0

        if rt.data>value:
            count =1

        count += self.above60(rt.left,value)
        count += self.above60(rt.right,value)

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
            if rt.data>value:
                rt.left=self.delt(rt.left,value)
            elif rt.data<value:
                rt.right=self.delt(rt.right,value)
            else:
                if rt.left is None:
                    return rt.right
                if rt.right is None:
                    return rt.left

                succ=self.succesor(rt)
                rt.data=succ.data
                rt.right=self.delt(rt.right,succ.data)
        return rt


    def succesor(self,temp):
        temp=temp.right
        while(temp is not None and temp.left is not None):
            temp=temp.left
        return temp


    def get_sum(self,rt):
        if rt is None:
            return 0
        else:
            return(
                rt.data+
                self.get_sum(rt.left)+
                self.get_sum(rt.right)
            )
    
    def get_count(self,rt):
        if rt is None:
            return 0
        else:
            return(
                1+self.get_count(rt.left)+
                self.get_count(rt.right)
            )

    def get_avg(self):
        total=self.get_sum(b1.root)
        count=self.get_count(b1.root)

        if count==0:
            return 0
        return total/count

b1=BST()
b1.insert(node(55))
b1.insert(node(35))
b1.insert(node(75))
b1.insert(node(25))
b1.insert(node(45))
b1.insert(node(65))
b1.insert(node(85))
b1.insert(node(15))
b1.insert(node(30))
b1.insert(node(40))
b1.insert(node(50))
b1.insert(node(90))


print("Asending Order:-")
b1.inorder(b1.root)

b1.min_max(b1.root)

print("Above Number:-",b1.above60(b1.root,50))

if b1.search(150):
    print("Founded")
else:
    print("Not Founded")

b1.delt(b1.root,40)
b1.inorder(b1.root)


print(b1.get_sum(b1.root))
print(b1.get_count(b1.root))
print(b1.get_avg())

