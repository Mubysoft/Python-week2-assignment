# 1. Creating an empty list
my_list= []

# 2. Appending each element to the empty list being created
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Output of new elements added
print(my_list)

# 3. Inserting '15' at the 2nd position
my_list[1] = 15


# 4a. Creating another list
new_list = [50, 60, 70]

# 4b. Now to extend my_ist to the new list
my_list.extend(new_list)

# 5. Removing the last element from 'my_list'
my_list.pop(6)

# 6. Sorting 'my_list in ascending order:
my_list.sort()

# This is to sort list in descending order
# my_list.sort(reverse=True)

# 7. To find and print the index of value'30' in a list

value = 30
index = my_list.index(value)


print('index of', value, 'is', index)





print(my_list)



