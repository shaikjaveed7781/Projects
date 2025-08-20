class CarNode:
    def __init__(self, car_number):
        self.car_number = car_number
        self.next = None


class ParkingLot:
    def __init__(self, capacity):
        self.capacity = capacity
        self.size = 0
        self.head = None

    # Park a new car
    def park_car(self, car_number):
        if self.size >= self.capacity:
            print("Parking lot is full. Cannot park more cars.")
            return

        new_car = CarNode(car_number)
        new_car.next = self.head
        self.head = new_car
        self.size += 1
        print(f"Car {car_number} parked successfully.")

    # Remove a car (exit)
    def exit_car(self, car_number):
        if self.head is None:
            print("Parking lot is empty.")
            return

        if self.head.car_number == car_number:
            self.head = self.head.next
            self.size -= 1
            print(f"Car {car_number} exited successfully.")
            return

        current = self.head
        while current.next:
            if current.next.car_number == car_number:
                current.next = current.next.next
                self.size -= 1
                print(f"Car {car_number} exited successfully.")
                return
            current = current.next

        print("Car not found in parking lot.")

    # Show all parked cars
    def display_parking(self):
        if self.head is None:
            print("No cars in parking lot.")
            return
        print("\nCurrently Parked Cars:")
        current = self.head
        while current:
            print(f"- Car {current.car_number}")
            current = current.next

    # Available slots
    def available_slots(self):
        return self.capacity - self.size


# Example Run
if __name__ == "__main__":
    lot = ParkingLot(capacity=3)

    lot.park_car("GJ01AB1234")
    lot.park_car("GJ01XY5678")
    lot.display_parking()
    print("Available slots:", lot.available_slots())

    lot.park_car("GJ05LM4321")
    lot.park_car("GJ02PQ9999")  # should show overflow

    lot.exit_car("GJ01XY5678")
    lot.display_parking()
    pri
