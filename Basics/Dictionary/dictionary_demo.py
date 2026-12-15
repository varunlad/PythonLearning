user = {"name": "Alice", "age": 30, "city": "New York"}
print(user)

print(user["name"])

user["age"] = 31
print(user)

user["email"] = 'abc@example.com'
print(user)

if "age" in user:
    print("Age is present in the dictionary.")
    del user["age"]


print(user)

print("Keys:", user.keys()) 
print("Values:", user.values())