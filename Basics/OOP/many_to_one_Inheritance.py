class Vechile:
    def move(self):
        print('can moves forward')
        
class Bike:
    def breaks(self):
        print('can apply breaks') 


class Car(Vechile, Bike):
    def color(self):
        print('car is in black color')
        
my_car = Car()
my_car.color()  
my_car.move()
my_car.breaks()        