# Assignment 1: Book & EBook

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.pages_read = 0

    def read(self, pages):
        self.pages_read += pages
        print(f"Read {pages} pages of '{self.title}'. Total read: {self.pages_read} pages.")

class EBook(Book):
    def __init__(self, title, author, battery=100):
        super().__init__(title, author)
        self.battery = battery

    def read(self, pages):
        if self.battery <= 0:
            print(f"Cannot read '{self.title}', battery empty!")
            return
        super().read(pages)
        self.battery -= pages * 2
        if self.battery < 0:
            self.battery = 0
        print(f"Battery left: {self.battery}%")

    def charge(self):
        self.battery = 100
        print(f"'{self.title}' is now fully charged!")

# usage output

print("Assignment 1: Book Demo")
b1 = Book("The Fashionista", "Abdulhammed Toibat")
b1.read(20)

eb1 = EBook("Flying Unicorns and Code", "Toibat Abdulhammed")
eb1.read(15)
eb1.read(20)
eb1.charge()
eb1.read(10)

# Assignment 2: Polymorphism Example

class Vehicle:
    def move(self):
        print("Vehicle moves")

class Car(Vehicle):
    def move(self):
        print("Zooming on the road")

class Plane(Vehicle):
    def move(self):
        print("Soaring through the sky")

class Boat(Vehicle):
    def move(self):
        print("Gliding on the water")

# usage output

print("\n Assignment 2: Polymorphism Demo")
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()