# class Student:
#     def __init__(self, name, roll_no, marks):
#         self.name = name
#         self.roll_no = roll_no
#         self.marks = marks

#     def display_details(self):
#         print(f"Name: {self.name}")
#         print(f"Roll No: {self.roll_no}")
#         print(f"Marks: {self.marks}")

#     def check_pass(self):
#         if self.marks >= 40:
#             print("Result: Passed ✅")
#         else:
#             print("Result: Failed ❌")


# # Example usage
# student1 = Student("Alice", 101, 75)
# student2 = Student("Bob", 102, 35)

# student1.display_details()
# student1.check_pass()

# print("\n")

# student2.display_details()
# student2.check_pass()

# class Rectangle:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width

#     def area(self):
#         return self.length * self.width

#     def perimeter(self):
#         return 2 * (self.length + self.width)


# # Example usage
# rect1 = Rectangle(10, 5)

# print("Length:", rect1.length)
# print("Width:", rect1.width)
# print("Area:", rect1.area())
# print("Perimeter:", rect1.perimeter())






# Base class
class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def display_vehicle_info(self):
        print(f"Brand: {self.brand}")
        print(f"Speed: {self.speed} km/h")


# Derived class
class Car(Vehicle):
    def __init__(self, brand, speed, fuel_type):
        super().__init__(brand, speed)  # Initialize base class attributes
        self.fuel_type = fuel_type

    def display_car_info(self):
        self.display_vehicle_info()  # Display base class info
        print(f"Fuel Type: {self.fuel_type}")


# Example usage
car1 = Car("Toyota", 180, "Petrol")
car1.display_car_info()
