
class node:
    def __init__(self, Product_ID, Product_Name, Quantity, Price):
        self.Product_ID = Product_ID
        self.Product_Name = Product_Name
        self.Quantity = Quantity
        self.Price = Price
        self.next = None


class sll:
    def __init__(self):
        self.head = None

    # Q1. Add Product
    def add(self, Product_ID, Product_Name, Quantity, Price):
        new_node = node(Product_ID, Product_Name, Quantity, Price)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new_node

    # Q2. Search Product
    def search(self, Product_ID):
        temp = self.head

        while temp is not None:
            if temp.Product_ID == Product_ID:
                return temp

            temp = temp.next

        return None

    # Q3. Update Quantity
    def update(self, Product_ID, Quantity):
        temp = self.search(Product_ID)

        if temp is not None:
            temp.Quantity = Quantity
            print("Quantity Updated")
        else:
            print("Product Not Found")

    # Q4. Delete Product
    def delt(self, Product_ID):
        prev = None
        temp = self.head

        while temp is not None:
            if temp.Product_ID == Product_ID:

                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next

                print("Product Deleted")
                return

            prev = temp
            temp = temp.next

        print("Product Not Found")

    # Q5. Display All Products
    def display(self):
        temp = self.head

        while temp is not None:
            print("ID:", temp.Product_ID)
            print("Name:", temp.Product_Name)
            print("Quantity:", temp.Quantity)
            print("Price:", temp.Price)
            print("----------------")

            temp = temp.next

    # Q6. Highest Price
    def highest(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head
        high = temp

        while temp is not None:
            if temp.Price > high.Price:
                high = temp

            temp = temp.next

        print("Highest Price Product:", high.Product_Name)
        print("Price:", high.Price)

    # Q7. Below Quantity Limit
    def below_quantity(self, limit):
        temp = self.head

        while temp is not None:
            if temp.Quantity < limit:
                print("ID:", temp.Product_ID)
                print("Name:", temp.Product_Name)
                print("Quantity:", temp.Quantity)
                print("Price:", temp.Price)
                print("----------------")

            temp = temp.next


# Object Creation
p = sll()

# Q1. Add Products
p.add(101, "Laptop", 5, 55000)
p.add(102, "Mouse", 2, 500)
p.add(103, "Keyboard", 8, 1200)
p.add(104, "Monitor", 1, 12000)
p.add(105, "Headphones", 3, 2500)
p.add(106, "Printer", 10, 8000)

# Q2. Search Product
result = p.search(103)

if result is not None:
    print("Product Found:", result.Product_Name)
else:
    print("Product Not Found")

# Q3. Update Quantity
p.update(101, 15)

# Q4. Delete Product
p.delt(104)

# Q5. Display All Products
print("\nAll Products:")
p.display()

# Q6. Highest Price
print("\nHighest Price:")
p.highest()

# Q7. Below Quantity Limit
print("\nProducts Below Quantity Limit:")
p.below_quantity(5)
