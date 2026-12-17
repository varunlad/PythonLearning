class car:
    wheels = 4
    name = ""
    color = ""
    
    def __init__(self, carName, carColor):
        self.name = carName
        self.color = carColor
    
    def describe(self):
        print(f"This car is a {self.color} {self.name} with {self.wheels} wheels.")
        
        
car1 = car('BMW', 'Black')  #creating object of the class
car1.describe() #accessing all the attributes of the class using the object

car2 = car('Audi', 'White')  
car2.describe() 
