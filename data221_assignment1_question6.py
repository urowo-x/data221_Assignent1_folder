def distribution_of_numbers_in_list(numbers):
    total_number = len(numbers)
    result = {}
    keys = sorted(set(numbers))
    for key in keys:
        number_less_than_key = sum(1 for n in numbers if n <= key)
        result[key] =  number_less_than_key / total_number * 100
    return result
numbers = input("put down numbers with space to separate them for making a list of integers: ").split()
print(distribution_of_numbers_in_list(numbers))
