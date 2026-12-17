class Vehicle:
    def move(self):
        print('car moves forward')
    
    
class Car(Vehicle):
    def color(self):
        print('car is in black color')
        
        
my_car = Car()
my_car.color()
my_car.move()