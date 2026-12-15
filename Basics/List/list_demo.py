my_list = ['apple', 'banana', 'cherry']
print(my_list)
my_list.append('orange')
print(my_list)
print(my_list[1])
# print(my_list[9]) # This will raise an IndexError 

my_list[1] = 'blueberry'
print(my_list)

del my_list[0]
print(my_list)
