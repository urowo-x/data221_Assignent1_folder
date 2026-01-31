def receive_string_and_returns_dictionary(list_of_string):
    result = {}
    #each key is a sting from the list
    for provided_string in list_of_string:
        result[provided_string] = {
            #length of the string
            'string length ': len(provided_string),
            #if is an even or odd
            'even or odd ': 'even' if len(provided_string) %2 == 0
            else 'odd'
        }
    return result
#asking for input and split by the space in between words and return it as list
list_of_string = input("put down words with space to separate them for making a list of sting: ").split()
output_results = receive_string_and_returns_dictionary(list_of_string)
print(output_results)