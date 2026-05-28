from abc import ABC, abstractmethod


# 1. Object-Oriented Programming (OOPs)

class Car(ABC):
    def __init__(self, color, mileage, speed, fuel_type):
        # Encapsulation: Private variables using double underscore
        self.__color = color
        self.__mileage = mileage
        self.__speed = speed
        self.__fuel_type = fuel_type

    # Abstract method
    @abstractmethod
    def get_info(self):
        # Accessing encapsulated attributes within the parent class
        return f"{self.__class__.__name__} Car | Color: {self.__color}, Mileage: {self.__mileage} km, Speed: {self.__speed} km/h, Fuel Type: {self.__fuel_type}"

# Inheritance
class Tesla(Car):
    def get_info(self): 
        return super().get_info()

class BMW(Car):
    def get_info(self): 
        return super().get_info()

class Audi(Car):
    def get_info(self):
        return super().get_info()

# Polymorphism
cars = [
    Tesla("Red", 500, 200, "Electric"),
    BMW("Black", 400, 180, "Gasoline"),
    Audi("White", 450, 190, "Diesel")
]

for car in cars:
    print(car.get_info())



# 2. Python Built-in Data Structures (Lists & Tuples)

my_list = [10, "Python", 3.14, True]
my_tuple = tuple(my_list)
print(my_tuple)
print(type(my_tuple))

list1 = [100]
print(list1)

list2 = [10, 20, 30, 40, 50]
print(list2)

list1 = [100, 5, 70, 40, 80]
list2 = [10, 20, 30, 40, 50]
list3 = [list1 + list2]
print(list3)
print(list3[0][2])

list1 = [100, 5, 70, 40, 80, 3, 50, 45, 77, 90, 23]
print(list1)
print(list1[:1])
print(list1[1:4:2])
print(list1[::2])
print(list1[::-1])



# 3. NumPy Library (Arrays & Matrices)

import numpy as np

v1 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(v1[v1 > 5])
print(v1 + 5)
print(v1 * 2)
print(v1[1:5])
print(v1[::-1])
print(v1[0:5:2])

s = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
s1 = np.array(s)
print(s1[1])
print(s1[1][2])
print(s1[-1])
print(s1[-1][-2])
print(s1[0][2])

s1[0][0] = 12
s2 = (s1 + s1)
print(s2)
print([[s1], [s1]])

A = np.array([[1, 2],
              [3, 4]])

B = np.array([[5, 6],
              [7, 8]])

print("Addition:")
print(A + B)

print("Multiplication:")
print(np.dot(A, B))