# What is list in python

# Collection of o=items(heterohgenous)

#ordered,duplicated,Mutable,,No sorting requried

#Homogeneous list
numbers=[10,20,30,40]

#Hetero
mixed=[10,"Name",100.5,False]

#Accessing element in the list

print(numbers[0])

#last value 
print(numbers[-1])

#slicing of a list
print(numbers[1:3])

#function of list

#1.Append()

numbers.append(80)
print(numbers)

#2.Insert
numbers.insert(2,100)
print("after insertion at position 2: ",numbers )

#3.Remove()
numbers.remove(100)
print("after removing 100:",numbers)

#4.pop()
numbers.pop(2)
print("after removing  index 2 from pop():",numbers)

#5.clear()
numbers.clear()
print("after clearing list:",numbers)