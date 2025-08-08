from abc import ABC, abstractmethod

class TransportService(ABC):
    @abstractmethod
    def start_service(self):
        pass

    @abstractmethod
    def end_service(self):
        pass

class Vehicle(TransportService):
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed
    
    def move(self):
        print(f"Vehicle {self.name} is moving")
    
    def start_service(self):
        print(f"The {self.name} vehicle is starting at a speed of {self.speed}km/h")
    
    def end_service(self):
       print(f"The {self.name} vehicle serrvice ends at a speed of {self.speed}km/h")

class Car(Vehicle):
    def move(self):
        print(f"Car {self.name} is driving")

class Bike(Vehicle):
    def move(self):
        print(f"Bike {self.name} is riding")


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Driver(Person):
    def __init__(self, name, age, license_number):
        super().__init__(name, age)
        self.license_nuber = license_number

class CarDriver(Driver):
    def __init__(self, name, age, license_number, car_assigned):
        super().__init__(name, age, license_number)
        self.car_assigned = car_assigned

class Reviewable:
    def __init__(self, rating, review):
        self.rating = rating
        self.review = review
    
    def show_review(self):
        print(f"Rating: {self.rating}/5")
        print(f"Review: {self.review}")

class ReviewedVehicle(Vehicle, Reviewable):
    def __init__(self, name, speed, rating, review):
        Vehicle.__init__(self, name, speed)
        Reviewable.__init__(self, rating, review)
    
    def show_details(self):
        print(f"Vehicle Name: {self.name}, Speed: {self.speed}km/h")
        self.show_review()

if __name__ == "__main__":
    car1 = Car("Toyota", 120)
bike1 = Bike("Yamaha", 80)


car_driver = CarDriver("Alfred", 43, "LN0011","car")
bike_rider = Driver("Micky",28,"LN0012")

reviewed_car = ReviewedVehicle("Honda Civic", 110, 4.5, "Smooth ride!")
reviewed_bike = ReviewedVehicle("Kawasaki", 95, 4.0, "Fast and reliable.")

car1.start_service()
print(car1.move())
car1.end_service()

bike1.start_service()
print(bike1.move())
bike1.end_service()


print(reviewed_car.show_details())
print(reviewed_bike.show_details())
