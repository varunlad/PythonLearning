#Literally "many forms"—the ability for functions, operators, or objects 
# to take multiple forms or behave differently based on context, parameters, 
# or actual runtime type

class Animal:
    def speak(self):
        print("Animal makes sound")
        
        
class Dog(Animal):
    def speak(self):
        print("Dog barks")
        

class Cat(Animal):
    def speak(self):
        print("Cat meows")

dog= Dog()
cat= Cat()
dog.speak()
cat.speak()