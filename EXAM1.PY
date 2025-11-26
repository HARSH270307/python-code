
class Car:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def display_info(self):
        print(f"Car Brand: {self.brand}")
        print(f"Price: ₹{self.price}")

class ElectricCar(Car):
    def __init__(self, brand, price, battery_capacity):
        super().__init__(brand, price)
        self.battery_capacity = battery_capacity

    def display_info(self):
        super().display_info()
        print(f"Battery Capacity: {self.battery_capacity} kWh")

if __name__ == "__main__":
    car1 = Car("Maruti Suzuki", 1800000)
    car1.display_info()
    ecar1 = ElectricCar("Tesla", 7000000, 85)
    ecar1.display_info()
