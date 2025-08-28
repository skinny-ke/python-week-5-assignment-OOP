class Car:
    def move(self):
        print("Driving ")

class Plane:
    def move(self):
        print("Flying ")

# Function that calls move (demonstrates polymorphism)
def make_it_move(vehicle):
    vehicle.move()

car = Car()
plane = Plane()

make_it_move(car)    # Driving 
make_it_move(plane)  # Flying 
