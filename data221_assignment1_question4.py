from random import random

value = [random()for i in range(20)]
x = random()
# my logic here
#sort
value.sort()
#value greater or equal to x
value_greater_equal_to_x = []
#for loop
for i in value:
    if i < x:
        continue
    elif i >= x:
        value_greater_equal_to_x.append(i)

#print
print('the list is: ',value_greater_equal_to_x)
print('x is: ', x)
print("first value closest to x and bigger is: ",value_greater_equal_to_x[0])