# SmartTransportSystem
SELF PRACTICE MAJOR PROJECT 1

## Author
Lansana Alfred Braima

## Year Published
August 08 2025

# Transport Service System

## Overview
## Overview
This is a **mini project** designed to test and demonstrate my skills in Python Object-Oriented Programming (OOP). It covers key OOP concepts such as abstraction, inheritance, method overriding, and multiple inheritance.

## Features
- Abstract base class enforcing a contract for starting and ending transport services.
- Concrete vehicle classes (`Car` and `Bike`) inheriting common vehicle behavior.
- Person and Driver classes to model users with driving licenses.
- Reviewable vehicles that include user ratings and reviews.
- Demonstrates method overriding and multiple inheritance.

## Code Structure

### Classes

#### `TransportService` (Abstract Base Class)
- Defines two abstract methods:
  - `start_service()`: To initiate the service.
  - `end_service()`: To conclude the service.

#### `Vehicle` (Inherits from `TransportService`)
- Attributes:
  - `name`: Name/model of the vehicle.
  - `speed`: Maximum speed of the vehicle (km/h).
- Methods:
  - `move()`: Prints a message indicating the vehicle is moving.
  - Implements abstract methods `start_service()` and `end_service()`.

#### `Car` (Inherits from `Vehicle`)
- Overrides `move()` to specify car-specific movement message.

#### `Bike` (Inherits from `Vehicle`)
- Overrides `move()` to specify bike-specific movement message.

#### `Person`
- Attributes:
  - `name`
  - `age`

#### `Driver` (Inherits from `Person`)
- Adds:
  - `license_number`: Driver's license ID.

#### `CarDriver` (Inherits from `Driver`)
- Adds:
  - `car_assigned`: The car assigned to the driver.

#### `Reviewable`
- Attributes:
  - `rating`: Numerical rating (out of 5).
  - `review`: Text review.
- Methods:
  - `show_review()`: Prints rating and review.

#### `ReviewedVehicle` (Inherits from `Vehicle` and `Reviewable`)
- Combines vehicle attributes with review capabilities.
- Method `show_details()` prints vehicle details and its review.

## Usage Example
if __name__ == "__main__":
    car1 = Car("Toyota", 120)
    bike1 = Bike("Yamaha", 80)

    car_driver = CarDriver("Alfred", 43, "LN0011", "car")
    bike_rider = Driver("Micky", 28, "LN0012")

    reviewed_car = ReviewedVehicle("Honda Civic", 110, 4.5, "Smooth ride!")
    reviewed_bike = ReviewedVehicle("Kawasaki", 95, 4.0, "Fast and reliable.")

    car1.start_service()
    car1.move()
    car1.end_service()

    bike1.start_service()
    bike1.move()
    bike1.end_service()

    reviewed_car.show_details()
    reviewed_bike.show_details()

## How to Run
Ensure you have Python 3.x installed.

Save the script as transport_service.py.

Run the script from the terminal or command prompt:

python transport_service.py

## Output
The Toyota vehicle is starting at a speed of 120km/h
Car Toyota is driving
The Toyota vehicle service ends at a speed of 120km/h
The Yamaha vehicle is starting at a speed of 80km/h
Bike Yamaha is riding
The Yamaha vehicle service ends at a speed of 80km/h
Vehicle Name: Honda Civic, Speed: 110km/h
Rating: 4.5/5
Review: Smooth ride!
Vehicle Name: Kawasaki, Speed: 95km/h
Rating: 4.0/5
Review: Fast and reliable.

## Notes
TransportService is an abstract base class using Python's abc module to enforce implementation of core service methods.

ReviewedVehicle demonstrates multiple inheritance, combining features from both Vehicle and Reviewable.

The code includes method overriding to customize behavior for specific vehicle types (Car, Bike).



