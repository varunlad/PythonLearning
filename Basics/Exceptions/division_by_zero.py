try:
    number = 100
    divisor = int(input("Enter a divisor: "))
    result = number/divisor
    print("Result of division:", result)
    
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except ValueError:
    print("Error: Invalid input. Please enter a valid integer.")

except Exception as e:
    print("An unexpected error occurred:", str(e))
    
else:
    print("Division was successful.")
    
finally:
    print("Execution completed.")