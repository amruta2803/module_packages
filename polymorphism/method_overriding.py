class Vehicle:
    def move(self):
        print("Vehicle is moving")


class Car(Vehicle):
    def move(self):
        print("Driving on the road")


class Cycle(Vehicle):
    def move(self):
        print("Pedalling on the road")


c = Car()
b = Cycle()

c.move()
b.move()