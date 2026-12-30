1 #Creating a Class and Object
class Student:
    def display(self):
        print("Welcome to Python OOP")
s = Student()
s.display()

2 #Constructor
class Student:
    def __init__(self):
        print("Constructor Executed")
s1 = Student()

3 #Parameterized Constructor
class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def display(self):
        print("Name :",self.name)
        print("Roll :",self.roll)
s=Student("Rahul",101)
s.display()

4 #Student Result
class Student:
    def __init__(self,name,m1,m2,m3):
        self.name=name
        self.m1=m1
        self.m2=m2
        self.m3=m3
     def result(self):
        total=self.m1+self.m2+self.m3
        average=total/3
        print("Total =",total)
        print("Average =",average)
student=Student("Rahul",80,75,90)
student.result()

5 #Single Inheritance
class Person:
    def show(self):
        print("Person Class")
class Student(Person):
    def display(self):
        print("Student Class")
obj=Student()
obj.show()
obj.display()

6 #Multilevel Inheritance
class University:
    def university(self):
        print("Aditya University")
class School(University):
    def school(self):
        print("School of Computing")
class Student(School):
    def student(self):
        print("MCA Student")
s=Student()
s.university()
s.school()
s.student()

7 #Hierarchical Inheritance
class Person:
    def display(self):
        print("Person Details")
class Student(Person):
    pass
class Faculty(Person):
    pass
Student().display()
Faculty().display()

8 #Multiple Inheritance
class Father:
    def house(self):
        print("House")
class Mother:
    def jewels(self):
        print("Jewels")
class Child(Father,Mother):
    pass
c=Child()
c.house()
c.jewels()

9 #Method Overriding
class Animal:
    def sound(self):
        print("Animal Sound")
class Dog(Animal):
    def sound(self):
        print("Bark")
Dog().sound()

10 #Method Overloading (Using Default Arguments)
class Calculator:
    def add(self,a,b=0,c=0):
        print(a+b+c)
obj=Calculator()
obj.add(5)
obj.add(5,10)
obj.add(5,10,15)

11 #Encapsulation
class Bank:
    def __init__(self):
        self.__balance=5000
    def show(self):
        print(self.__balance)
b=Bank()
b.show()

12 #Abstraction
from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Square(Shape):
    def __init__(self,a):
        self.a=a
    def area(self):
        print("Area =",self.a*self.a)
Square(5).area()

13 #Employee Salary
class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def display(self):
        print(self.name)
        print(self.salary)
e=Employee("Rahul",50000)
e.display()

14 #Library Book Management
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    def display(self):
        print(self.title)
        print(self.author)
book=Book("Python","Guido")
book.display()

15 #Banking Account Class
class Bank:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
    def withdraw(self,amount):
        if amount<=self.balance:
        self.balance-=amount
        else:
            print("Insufficient Balance")
    def display(self):
        print("Customer :",self.name)
        print("Balance :",self.balance)
customer=Bank("Rahul",10000)
customer.deposit(5000)
customer.withdraw(3000)
customer.display()
