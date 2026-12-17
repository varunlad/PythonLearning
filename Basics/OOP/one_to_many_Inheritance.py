class Vehicle:
    def moves(self):
        print('car moves forward')
        
class Car1(Vehicle): 
    def color(self):
        print('car is in black color')        \

class Car2(Vehicle):
    def color(self):
        print('car is in white color')
        
my_car1 = Car1()
my_car2 = Car2()

my_car1.color()
my_car1.moves()
my_car2.color()
my_car2.moves()             