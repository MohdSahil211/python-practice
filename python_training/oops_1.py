# class MyClass:
#   x = 5

# p1 = MyClass()
# print(p1.x)


# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand   # Attribute (data)
#         self.color = color   # Attribute (data)
# car1 = Car("BMW", "Black")
# car2 = Car("Tesla", "White")

# print(car1.brand)  # Output: BMW
# print(car2.color)

# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#     # A method (action the car can perform)
#     def start_engine(self):
#         print(f"The {self.color} {self.brand} engine is now running!")

#     def honk(self):
#         print(f"{self.brand} goes: Beep beep!")

# # Build the objects
# my_car = Car("Porsche", "Red")
# friend_car = Car("Jeep", "Green")

# Call their methods
# my_car.start_engine()   # Output: The Red Porsche engine is now running!
# friend_car.honk()

# class Solution:
#     def mySqrt(self, x)
#         if x < 2:
#             return x
        
#         i = 1
#         while i * i <= x:
#             i += 1
            
#         return i - 1

# class Cart:
#     def __init__(self, owner):
#         self.owner = owner
#         self.items = []

# # using __init__
# class Book:
#     def __init__(self,title, author, pages = 100):
#         self.title = title
#         self.author = author
#         self.pages = pages
# book1 = Book("Atomic Habits", "James Clear", 250)
# book2 = Book("The Alchemist", "Paulo Coelho") 

# print(book1.title, book1.pages)
# print(book2.title, book2.pages)

# class Person:
#   def __init__(self, name, age, city, country):
#     self.name = name
#     self.age = age
#     self.city = city
#     self.country = country

# p1 = Person("Linus", 30, "Oslo", "Norway")

# print(p1.name)
# print(p1.age)
# print(p1.city)
# print(p1.country)


# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return 'hellop'

# p1 = Person("Emil", 36)
# print(p1)

# print(Person)

# p1 = Product.from_string("Laptop-50000")
# p2 = Product("Mouse", 1000)

# # Using an Object Mutator Method
# p2.update_price(1200)

# # Using a Class Configurator Method (updates BOTH p1 and p2)
# Product.set_tax_rate(0.10)

# # Using __str__ and Accessor Method automatically via print()
# print(p1)   # Laptop: ₹55000.00
# print(p2)   # Mouse: ₹1320.00

# # Using Static Method directly on the class
# print(Product.is_valid_price(-50))

# class Discount:
#     def apply(self, price):
#         return 0

# class RegularDiscount(Discount):
#     def apply(self, price):
#         return price * 0.05

# class VIPDiscount(Discount):
#     def apply(self, price):
#         return price * 0.20


# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age

#   def __str__(self):
#     return f"Person('{self.name}', {self.age})"

# p1 = Person("Tobias", 25)
# print(p1)


# class Book:
#     def __init__(self, title, pages):
#         self.title = title
#         self.pages = pages

#     # For end users: clean and easy to read
#     def __str__(self):
#         return f"'{self.title}' ({self.pages} pages)"

#     # For developers: clear, exact, ideally looks like code to recreate it
#     def __repr__(self):
#         return f"Book(title='{self.title}', pages={self.pages})"

# b = Book("Atomic Habits", 250)

# print(b)        # Calls __str__  -> 'Atomic Habits' (250 pages)
# # print(repr(b))  # Calls __repr__ -> Book(title='Atomic Habits', pages=250)
# # print([b])

# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age

#   def __eq__(self, other):
#     print(self.name,'-----',other.name)
#     return self.name == other.name and self.age == other.age

# p1 = Person("Linus", 30)
# p2 = Person("Linus", 30)

# # print(p1 == p2)
# class Person:
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age

#   def __add__(self, other):
#     return self.age + other.age

# p1 = Person("Emil", 22)
# p2 = Person("Tobias", 19)

# print(p1 + p2)

# class ClickCounter:
#   def __init__(self):
#     self.clicks = 0

#   def __call__(self):
#     self.clicks += 1
#     return self.clicks

# button_clicks = ClickCounter()
# print(button_clicks()   )

# l = [1, 2, 3, 5]          # Or: l = list((1, 2, 3, 5))

# print(l.__dir__())         # Lists all attributes & methods (same as dir(l))
# print(l.__repr__())        # '[1, 2, 3, 5]' (same as repr(l))
# print(l.__lt__([1, 3]))    # True, because 1 < 2 (same as l < [2, 0])

# # print(l.__class__())

# print(3 in l)


# class Person:
#     def __init__(self, fname, lname):
#         print(self,'1111111111')
#         self.firstname = fname
#         self.lastname = lname

#     @staticmethod
#     def printname():
#         print('hello')


# class Student(Person):
#   def __init__(self, fname, lname):
#     print(self,'2222222222')
#     # self.firstname = fname
#     # self.lastname = lname
#     super().__init__(fname, lname)
#     self.printname()



# x = Student("Mike", "Olsen")
# x.printname()
# # print(x.printname())


# class Person:
#   def __init__(self, fname, lname):
#     self.firstname = fname
#     self.lastname = lname

# #   @staticmethod
#   def printname():
#     print('hello')

# class Student(Person):
#   def __init__(self, fname, lname, year):
#     self.printname()
#     # super().__init__(fname, lname)
#     # print(self.firstname)
#     # self.graduationyear=year
#     # self.fname=fname
#     # print(self.fname)


# x = Student("Mike", "Olsen", 2019)

# print(x.graduationyear)

# x.printname()

# Student.printname(x)
# class Vehicle:
#     def __init__(self, brand):
#         self.brand = brand

#     def start(self):
#         return f"{self.brand} starting..."

# class Car(Vehicle):
#     def __init__(self, brand, doors):
#         super().__init__(brand)      # 1. super() runs Vehicle.__init__
#         self.doors = doors

#     def start(self):
#         parent_msg = super().start() # 1. super() can also extend normal methods!
#         return f"{parent_msg} Ready with {self.doors} doors."

# class ElectricCar(Car):
#     pass

# ev = ElectricCar("Tesla", 4)

# # Using super() through start()
# print(ev.start())
# # Output: Tesla starting... Ready with 4 doors.

# # 2. isinstance() checks object -> class (works for parents too!)
# print(isinstance(ev, ElectricCar))  # True
# print(isinstance(ev, Car))          # True (ElectricCar is a Car)
# print(isinstance(ev, Vehicle))      # True (Car is a Vehicle)
# print(isinstance(ev, str))          # False

# # 3. issubclass() checks class -> class
# print(issubclass(ElectricCar, Vehicle))  # True
# print(issubclass(Vehicle, Car))          # False

# # 4. mro() shows Python's lookup path
# print(ElectricCar.mro())
# # Output: [<class 'ElectricCar'>, <class 'Car'>, <class 'Vehicle'>, <class 'object'>]
# class A:
#     def greet(self):
#         return "From A"

# class B(A):
#     def greet(self):
#         return "From B"

# class C(A):
#     def greet(self):
#         return "From C"

# class D(B, C):   # B is listed BEFORE C
#     pass

# d = D()
# print(d.greet())   # Output: From B
# print(D.mro())


# from turtle import circle


# def safe_area(shape):
#     if hasattr(shape, "area"):
#         print("Area:", shape.area())
#     else:
#         print("This object has no area() method")

# safe_area(circle(2))
# safe_area("hello")     


# d=dict({'a':1,'b':2})

# print(len(d))



# l=list(1,2,3)

# print(len(l))


# class Student:
#     def __init__(self, name):
#         self.name = name

#     @staticmethod
#     def from_string(name):
#         print(name)
#         return name    # Hardcoded to Student!

# class CollegeStudent(Student):
#     pass

# c = CollegeStudent.from_string("Sahil")
# print(c)
# print(type(c))

# print(c.from_string('dded'))

# class Order:
#     def __init__(self, items):
#         self.items = items

#     def total(self):
#         return sum(self.items)
# class EmailNotifier:
#     def send_email(self,amount):           
#         print(f"Emailing ₹{amount}")
# order = Order([200, 300])
# EmailNotifier().send_email(order.total())

# SOLID WITH EXAMPLE

# 1. S — Single Responsibility Principle (SRP)
# A class should have only one job (one reason to change).
# Without SRP (Bad)
# Order calculates the price and prints/emails the receipt. If you change the email text, you risk breaking price math.
# class Order:
#     def __init__(self, items):
#         self.items = items

#     def total(self):
#         return sum(self.items)

# class EmailNotifier:
#     def send_receipt(self, amount):
#         print(f"Email sent: Paid ₹{amount}")

# order = Order([200, 300])
# EmailNotifier().send_receipt(order.total())   # Email sent: Paid ₹500

# 2. O — Open / Closed Principle (OCP)
# Code should be open for adding new features, but closed for editing old working code.
# Without OCP (Bad)
# Every time a new discount launches, you have to open get_discount() and edit its if/elif chain.

# from abc import ABC, abstractmethod

# class Discount(ABC):
#     @abstractmethod
#     def apply(self, price):
#         pass

# class VIPDiscount(Discount):
#     def apply(self, price):
#         return price * 0.20

# class FestivalDiscount(Discount):
#     def apply(self, price):
#         return price * 0.10
    
# # New discount? Just add a new class—never touch old classes!
# print(VIPDiscount().apply(1000))       # 200.0
# print(FestivalDiscount().apply(1000))  # 100.0

# 3. L — Liskov Substitution Principle (LSP)
# child class must work anywhere its parent class is expected, without crashing or breaking rules.
# Without LSP (Bad)
# If Payment promises a refund() method, but CashOnDelivery can't do instant online refunds and raises an error, 
# swapping CashOnDelivery in crashes the app.
# class Payment:
#     def pay(self, amount):
#         print(f"Paid ₹{amount}")

# class OnlinePayment(Payment):
#     def refund(self, amount):
#         print(f"Refunded ₹{amount} online")

# class CashOnDelivery(Payment):   # Doesn't promise refund()!
#     pass

# 3. L — Liskov Substitution Principle (LSP)
# Meaning: A child class must work anywhere its parent class is expected, without crashing or breaking rules.

# Without LSP (Bad)
# If Payment promises a refund() method, but CashOnDelivery can't do instant online refunds and raises an error, swapping CashOnDelivery in crashes the app.

# class Payment:
#     def pay(self, amount):
#         print(f"Paid ₹{amount}")

# class OnlinePayment(Payment):
#     def refund(self, amount):
#         print(f"Refunded ₹{amount} online")

# class UPI(OnlinePayment):
#     pass

# class CashOnDelivery(Payment):   # Only promises pay(), NOT refund()
#     pass

# # Any Payment child (UPI OR CashOnDelivery) works safely here!
# def make_payment(payment: Payment, amount):
#     payment.pay(amount)

# # Only OnlinePayment children (like UPI) are accepted here!
# def cancel_order(payment: OnlinePayment, amount):
#     payment.refund(amount)

# make_payment(UPI(), 500)             # Works!
# make_payment(CashOnDelivery(), 500)  # Works!
# cancel_order(UPI(), 500)             # Works!


# 4. I — Interface Segregation Principle (ISP)
# Don't force a class to implement methods it doesn't use. Keep abstract rulebooks small and specific.
# Without ISP (Bad)
# Putting buy_item() and add_stock() in one big StoreUser class forces a Customer to write a dummy add_stock() method.

# from abc import ABC, abstractmethod
# class Buyer(ABC):
#     @abstractmethod
#     def buy_item(self): pass

# class Seller(ABC):
#     @abstractmethod
#     def add_stock(self): pass

# class Customer(Buyer):            # Only implements what a Customer does
#     def buy_item(self):
#         print("Customer bought an item")

# class Admin(Buyer, Seller):       # Can do both!
#     def buy_item(self): print("Admin bought an item")
#     def add_stock(self): print("Admin added stock")

# c = Customer()
# c.buy_item()

# a = Admin()
# a.buy_item()
# a.add_stock()


# 5. D — Dependency Inversion Principle (DIP)
# High-level classes shouldn't be hardcoded to one specific tool—pass the tool in from outside so it's plug-and-play.

# from abc import ABC, abstractmethod

# # Step 1: The Rulebook (Abstraction)
# class Speaker(ABC):
#     @abstractmethod
#     def play_sound(self, song):
#         pass

# # Step 2: Specific Speakers (Low-level tools) follow the rulebook
# class WiredSpeaker(Speaker):
#     def play_sound(self, song):
#         print(f"Playing '{song}' on Wired Speaker")

# class BluetoothSpeaker(Speaker):
#     def play_sound(self, song):
#         print(f"Playing '{song}' on Bluetooth Speaker")

# # Step 3: Main Class (High-level) accepts ANY Speaker from outside
# class MusicPlayer:
#     def __init__(self, speaker: Speaker):
#         self.speaker = speaker   # Saved whatever was plugged in!

#     def start(self, song):
#         self.speaker.play_sound(song)

# # Step 4: Plug in any speaker without touching MusicPlayer!
# player1 = MusicPlayer(WiredSpeaker())
# player1.start("Shape of You")     # Playing 'Shape of You' on Wired Speaker

# player2 = MusicPlayer(BluetoothSpeaker())
# player2.start("Shape of You")     # Playing 'Shape of You' on Bluetooth Speaker


