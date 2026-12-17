# Encapsulation is the practice of wrapping data and the actions that work on that data 
# into a single unit—and usually limiting direct outside access to the internals. 
# Think of it like a medicine capsule: you get what's inside through a controlled 
# shell without messing with the raw ingredients directly

class Employee:
    name = "John Doe"  # public attribute
    __salary = 50000   # private attribute
    
    def get_salary(self):
        return self.__salary  # public method to access private attribute
    

class Run:
    emp = Employee()
    print(emp.name)  # Accessing public attribute
    #print(emp.__salary)  # This will raise an AttributeError because __salary is private
    print(emp.get_salary())  # Accessing private attribute through public method