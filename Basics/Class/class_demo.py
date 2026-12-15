class car:
    wheels = 4
    name = "BMW"
    color = "Black"
    
    def describe(self):
        print(f"This car is a {self.color} {self.name} with {self.wheels} wheels.")
        
        
car1 = car()  #creating object of the class
car1.describe() #accessing all the attributes of the class using the object

car2= car()  
car2.describe() 
