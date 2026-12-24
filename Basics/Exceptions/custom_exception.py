age = int(input("Enter your age: "))
if age < 18:
    raise ValueError("Age must be 18 or older to proceed.")

print("You are eligible to proceed.")