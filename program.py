# Program to add one to a number represented as a list

def add_one(num_list):
    number = 0
    
    # Convert list to number
    for digit in num_list:
        number = number * 10 + digit
    
    # Add one
    number = number + 1
    
    # Convert number back to list
    result = [int(d) for d in str(number)]
    
    return result


# Example
num_list = [1, 2, 3]
print("Original List:", num_list)

new_list = add_one(num_list)
print("After Adding One:", new_list)