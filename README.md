# Data 221 Assignment 1

Jerry Xu 

UCID:30245408

### Question 1: Controlled multiplication loop

- Let user input an integer for threshold 

- Make sure is an integer

- Set starting integer and product 1 because they are the base value 

- While the product is less than the threshold user had input, munltiply the product by starting integer+1 to get the next product and make sure to store the after +1 integer in the loop for next loop

- If product is greater or equal to the threshold user had input then stop the loop, print out the product and the integer that cost this result

---

### Question 2: Nested dictionary form strings

- Define a function and creat an empty dictionary name result

- After user provide a list with space to seperate each string, .split() help to make it a list

- use len() and divide the number by 2 to figure if is a odd number or even number

- return and save all of it in to the empty dictionary created and print it

---

### Question 3: Safe function application

- define a function using x and y value return it as x to the power of y

- provide pairs with random numbers inside [ ]

- set result as an empty list

- use for loop to check the y values in pairs if is negative value

- if is greater or equal to 0, apply the power function into that specific pair and store it inside the result list and continue the next loop

- if not greater or equal to 0, continue with the next pair untill gone thru all the pairs being provided

- print the result[ ]

---

### Question 4: Sorted search with condition

- import random function

- set value equal to a 20 number list and x to a random number

- sort the list and creat another empty list for value greater than random number x

- for loop the value list check if number is greater or equal to x, if so add those number into the enpty list and print out x value

- numbers greater, equal to x and using [0] to find the closest value to x because the list is already sorted

---

### Question 5: Circle area comparison with validation

- define a function and ask for input for radius of both circle

- check if input is integer, except ValueError and print message

- check if input is greater than zero, if not print error message

- do the calculation for both circle area and compare the size and calculate the percentage

- print the values

---

### Question 6: Distribution analyst

- define a function using numbers

- set a value to calculate the total number being in the list for calculation

- set an empty dictionary for results

- set sorted set numbers that user had input to keys for analyze

- for loop all the keys being sorted and do the calculation to return solution into result dictionary to get distribution analyze

- print it
---

### Question 7: Time converstion function

- define a function for calculation

- make sure input is an integer between 0 - 86400 or else print error message

- calculate using if else statement

- print out the result

---

### Question 8: Pandas dataframe with computed column

- install pandas using terminal "pip install pandas"

- use the data provided

- transfer data into DataFrame, add a coloum "D" and define it as the sum of "ABC"

- print the after data frame with coloum "D"
