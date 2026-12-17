#  A mechanism where a derived class (child/subclass) acquires attributes 
# and methods from an existing base class (parent/superclass), 
# creating an "is-a" relationship

#Why it's used: Cuts down duplicate code, organizes class hierarchies, and 
# supports code reuse (subject to visibility rules like private members).

class Vehicle:
    def move(self):
        print('car moves forward')
    
    
class Car(Vehicle):
    def color(self):
        print('car is in black color')
        
        
my_car = Car()
my_car.color()
my_car.move()