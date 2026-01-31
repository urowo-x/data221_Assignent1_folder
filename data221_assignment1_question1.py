#store the thresh hold value
thresh_hold = input("Type a thresh hold number: ")
thresh_hold = int(thresh_hold)
starting_integer = 1
product = 1
#keep track of the multiplier
while product < thresh_hold:
    product = product * (starting_integer + 1)
    starting_integer = starting_integer + 1
    print(starting_integer)
#print final results
else:
    print('the product is: ', product)
    print('the integer cause the exceeding is: ', starting_integer)
