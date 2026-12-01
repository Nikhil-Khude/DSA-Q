class node:
    def __init__(self,Patient_ID, Patient_Name, Age,Consultation_Fee):
        self.Patient_ID=Patient_ID
        self.Patient_Name=Patient_Name
        self.Age=Age
        self.Consultation_Fee=Consultation_Fee
        self.next=None

class hp:
    def __init__(self):
        self.head=None

    def add(self,Patient_ID, Patient_Name, Age,Consultation_Fee):
        new_node=node(Patient_ID, Patient_Name, Age,Consultation_Fee)
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node

    def search(self,Patient_ID):
        temp=self.head
        while temp is not None:
            if temp.Patient_ID==Patient_ID:
                return temp
            temp=temp.next
        return None

    def update(self,Age,Patient_ID):
        temp=self.search(Patient_ID)
        if temp is not None:
            temp.Age=Age
            print("Age Updated",temp.Age)
        else:
            print("Object Not Find")

    def delt(self,Patient_ID):
        if self.head is None:
            print("List Is Empty")

        prev=None
        temp=self.head

        while temp is not None:
            if temp.Patient_ID==Patient_ID:
                if prev is None:
                    self.head=temp.next
                else:
                    prev.next=temp.next
                print("Product Deleted",temp.Patient_ID)
                return
            prev=temp
            temp=temp.next

    def highest(self):
        temp=self.head
        high=temp
        while temp is not None:
            if temp.Consultation_Fee>high.Consultation_Fee:
                high=temp
            temp=temp.next

        print("Highest Price Product",high.Patient_ID)
        print("Fess:-",high.Consultation_Fee)


    def below(self,value):
        temp=self.head
        while temp is not None:
            if temp.Age<value:
                print("ID:-",temp.Patient_ID)
                print("Name:-",temp.Patient_Name)
                print("Age:-",temp.Age)
                print("Fee:-",temp.Consultation_Fee)
                print("__________________")
            temp=temp.next




    def display(self):
        temp=self.head
        while temp is not None:
            print("ID:-",temp.Patient_ID)
            print("Name:-",temp.Patient_Name)
            print("Age:-",temp.Age)
            print("Fee:-",temp.Consultation_Fee)
            print("__________________")
            temp=temp.next

p=hp()
p.add(101, "Rahul", 25, 500)
p.add(102, "Priya", 45, 1000)
p.add(103, "Amit", 18, 300)

p.display()

result = p.search(102)
if result is not None:
    print("ID:-",result.Patient_ID)
    print("Name:-",result.Patient_Name)
    print("Age:-",result.Age)
    print("Fee:-",result.Consultation_Fee)
    print("__________________")

p.update(50,102)
p.display()


p.delt(102)

p.highest()

p.below(20)