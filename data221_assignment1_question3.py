#define a function that computes x**y
def x_to_the_power_of_y(x,y) :
    return(x**y)

pairs = [(1,2),(3,-9),(5,5),(-1,1)]

result = []
#use a for loop with argument unpacking to call functions
for x,y in pairs:
    if y >= 0:
        #Store the valid results in a list and print the list.
        result.append(x_to_the_power_of_y(x,y))
        #skip negative y
    else:
        continue
#print result
print(result)
